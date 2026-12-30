#!/usr/bin/env python3
"""
redact_document.py - Local offline redaction of sensitive data from PDFs and images.

Features:
- 100% local on your machine (zero AI calls, zero tokens, zero network requests).
- Renders PDF pages to images via pdftoppm, extracts word-level bounding boxes
  with tesseract (TSV), applies patterns across full reconstructed lines (so IDs
  and IBANs split across spaces are still caught), paints solid black rectangles,
  and saves a flattened image-based PDF (no hidden selectable text underneath).
- Prints ONLY counts per category and output path — never prints redacted values.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

from PIL import Image, ImageDraw

BASE_DIR = Path(__file__).resolve().parent.parent
INBOX_DIR = Path(os.environ.get("FINANCEMX_INBOX_DIR", str(BASE_DIR / "documents_inbox")))
CLEAN_DIR = Path(os.environ.get("FINANCEMX_CLEAN_DIR", str(BASE_DIR / "documents_clean")))
DEFAULT_TERMS_FILE = Path(
    os.environ.get("FINANCEMX_TERMS_FILE", str(BASE_DIR / ".secrets" / "sensitive_terms.txt"))
)

SUPPORTED_EXTS = {".pdf", ".png", ".jpg", ".jpeg", ".webp"}


def detect_ocr_langs(preferred: Iterable[str] = ("eng", "dan", "ita", "deu", "fra", "spa")) -> str:
    """Automatically pick installed tesseract languages."""
    try:
        out = subprocess.check_output(
            ["tesseract", "--list-langs"],
            stderr=subprocess.DEVNULL,
            text=True,
        )
        installed = {line.strip() for line in out.splitlines()[1:] if line.strip()}
    except Exception:
        return "eng"

    chosen = [lang for lang in preferred if lang in installed]
    return "+".join(chosen) if chosen else "eng"


def load_custom_terms(terms_file: Optional[Path], extra_terms: List[str]) -> List[str]:
    terms: List[str] = []
    if terms_file and terms_file.is_file():
        for raw in terms_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw.strip()
            if line and not line.startswith("#"):
                terms.append(line)
    for t in extra_terms:
        t = t.strip()
        if t:
            terms.append(t)
    # Deduplicate preserving longest-first order
    seen = set()
    unique = []
    for t in sorted(terms, key=len, reverse=True):
        key = t.casefold()
        if key not in seen:
            seen.add(key)
            unique.append(t)
    return unique


# Patterns applied to each full reconstructed OCR line
LINE_PATTERNS: List[Tuple[str, re.Pattern[str], int]] = [
    # (category, regex, group_to_redact; 0 = entire match)
    (
        "national_id_nordic",
        re.compile(r"\b(?:0[1-9]|[12][0-9]|3[01])\s?(?:0[1-9]|1[0-2])\s?\d{2}\s*[-\u2013\u2014]?\s*\d{2}\s?\d{2}\b"),
        0,
    ),
    (
        "ssn_us",
        re.compile(r"\b\d{3}[-\s]\d{2}[-\s]\d{4}\b"),
        0,
    ),
    (
        "iban",
        re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){3,7}(?:\s?[A-Z0-9]{1,3})?\b"),
        0,
    ),
    (
        "card",
        re.compile(r"\b(?:\d{4}[\s\-]){3}\d{4}\b"),
        0,
    ),
    (
        "email",
        re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b"),
        0,
    ),
    (
        "tax_code_it",
        re.compile(r"\b[A-Z]{6}\d{2}[A-Z]\d{2}[A-Z]\d{3}[A-Z]\b", re.IGNORECASE),
        0,
    ),
    (
        "phone",
        re.compile(r"(?:\+\d{1,3}|00\d{1,3})[\s\-]?(?:\d[\s\-]?){7,11}\d\b"),
        0,
    ),
    # Explicit labels: redact only the value after the label
    (
        "national_id_label",
        re.compile(
            r"(?i)\b(?:cpr(?:\s*[-.]?\s*(?:nr|nummer))?|personnummer|ssn|social\s+security)\s*[:#]?\s*([0-9][0-9\s\-\u2013]{6,13}[0-9])"
        ),
        1,
    ),
    (
        "account_label",
        re.compile(
            r"(?i)\b(?:account(?:\s*(?:no|number|#))?|konto(?:\s*[-.]?\s*(?:nr|nummer))?|reg\.?\s*nr\.?|bankkonto|kontonr\.?)\s*[:#]?\s*([0-9][0-9\s\-]{3,16}[0-9])"
        ),
        1,
    ),
    (
        "phone_label",
        re.compile(
            r"(?i)\b(?:tlf\.?|telefon(?:nr\.?)?|mobil(?:nr\.?)?|tel\.?|phone)\s*[:#]?\s*(\+?[0-9][0-9\s\-]{6,15}[0-9])"
        ),
        1,
    ),
    (
        "vat_label",
        re.compile(
            r"(?i)\b(?:p\.?\s*iva|partita\s+iva|vat(?:\s*(?:no|id|number))?|cvr)\s*[:#]?\s*([A-Z]{0,2}[0-9]{8,11})\b"
        ),
        1,
    ),
]


def run_tesseract_tsv(img_path: Path, lang: str, psm: int = 3) -> List[Dict[str, str]]:
    cmd = [
        "tesseract",
        str(img_path),
        "stdout",
        "-l",
        lang,
        "--psm",
        str(psm),
        "tsv",
    ]
    env = {**os.environ, "OMP_THREAD_LIMIT": "1"}
    out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL, text=True, env=env)
    reader = csv.DictReader(io.StringIO(out), delimiter="\t")
    rows = []
    for row in reader:
        text = (row.get("text") or "").strip()
        if not text:
            continue
        try:
            conf = float(row.get("conf", "-1"))
        except ValueError:
            conf = -1.0
        if conf < 0:
            continue
        rows.append(row)
    return rows


def find_boxes_for_lines(
    tsv_rows: List[Dict[str, str]],
    custom_terms: List[str],
) -> Tuple[List[Tuple[int, int, int, int]], Dict[str, int]]:
    lines: Dict[Tuple[str, str, str, str], List[Dict[str, str]]] = defaultdict(list)
    for row in tsv_rows:
        key = (
            row.get("page_num", "1"),
            row.get("block_num", "0"),
            row.get("par_num", "0"),
            row.get("line_num", "0"),
        )
        lines[key].append(row)

    custom_patterns = [re.compile(re.escape(term), re.IGNORECASE) for term in custom_terms]

    boxes: List[Tuple[int, int, int, int]] = []
    seen_boxes = set()
    counts: Dict[str, int] = defaultdict(int)

    for tokens in lines.values():
        tokens.sort(key=lambda r: int(r.get("left", 0)))
        parts: List[str] = []
        spans: List[Tuple[int, int, Dict[str, str]]] = []
        cursor = 0
        for tok in tokens:
            w = tok["text"].strip()
            if not w:
                continue
            if parts:
                parts.append(" ")
                cursor += 1
            start = cursor
            parts.append(w)
            cursor += len(w)
            spans.append((start, cursor, tok))

        line_text = "".join(parts)
        if not line_text:
            continue

        matched_spans: List[Tuple[int, int, str]] = []
        for cat, pat, grp in LINE_PATTERNS:
            for m in pat.finditer(line_text):
                s, e = m.span(grp)
                if e > s:
                    matched_spans.append((s, e, cat))

        for pat in custom_patterns:
            for m in pat.finditer(line_text):
                s, e = m.span(0)
                if e > s:
                    matched_spans.append((s, e, "custom_term"))

        for ms, me, cat in matched_spans:
            hit_any = False
            for ts, te, tok in spans:
                if ts < me and te > ms:
                    left = int(tok["left"])
                    top = int(tok["top"])
                    width = int(tok["width"])
                    height = int(tok["height"])
                    box = (left, top, left + width, top + height)
                    if box not in seen_boxes:
                        seen_boxes.add(box)
                        boxes.append(box)
                    hit_any = True
            if hit_any:
                norm = cat.replace("_label", "")
                counts[norm] += 1

    return boxes, dict(counts)


def redact_image(
    img_path: Path,
    lang: str,
    custom_terms: List[str],
    padding: int = 4,
    fill_color: Tuple[int, int, int] = (0, 0, 0),
) -> Tuple[Image.Image, Dict[str, int], int]:
    tsv_rows = run_tesseract_tsv(img_path, lang=lang)
    boxes, counts = find_boxes_for_lines(tsv_rows, custom_terms)

    img = Image.open(img_path).convert("RGB")
    draw = ImageDraw.Draw(img)
    w, h = img.size
    for left, top, right, bottom in boxes:
        draw.rectangle(
            [
                max(0, left - padding),
                max(0, top - padding),
                min(w, right + padding),
                min(h, bottom + padding),
            ],
            fill=fill_color,
        )
    return img, counts, len(boxes)


def process_file(
    src: Path,
    dst: Path,
    lang: str,
    custom_terms: List[str],
    dpi: int = 200,
    padding: int = 4,
) -> Dict[str, object]:
    if not src.is_file():
        raise FileNotFoundError(f"File not found: {src}")
    ext = src.suffix.lower()
    if ext not in SUPPORTED_EXTS:
        raise ValueError(f"Unsupported format: {ext}")

    total_counts: Dict[str, int] = defaultdict(int)
    total_boxes = 0
    pages: List[Image.Image] = []

    with tempfile.TemporaryDirectory(prefix="redact_") as tmp:
        tmp_dir = Path(tmp)
        if ext == ".pdf":
            prefix = tmp_dir / "page"
            subprocess.check_call(
                ["pdftoppm", "-png", "-r", str(dpi), str(src), str(prefix)],
                stderr=subprocess.DEVNULL,
            )
            page_paths = sorted(tmp_dir.glob("page-*.png"))
            if not page_paths:
                raise RuntimeError("No pages extracted from PDF.")
        else:
            page_paths = [src]

        for p in page_paths:
            img, counts, n_boxes = redact_image(
                p, lang=lang, custom_terms=custom_terms, padding=padding
            )
            pages.append(img)
            total_boxes += n_boxes
            for k, v in counts.items():
                total_counts[k] += v

    dst.parent.mkdir(parents=True, exist_ok=True)
    if ext == ".pdf" or dst.suffix.lower() == ".pdf":
        first, rest = pages[0], pages[1:]
        first.save(
            dst,
            "PDF",
            resolution=float(dpi),
            save_all=True,
            append_images=rest,
            quality=88,
        )
    else:
        pages[0].save(dst)

    try:
        os.chmod(dst, 0o600)
    except OSError:
        pass

    return {
        "input": str(src),
        "output": str(dst),
        "pages": len(pages),
        "lang": lang,
        "redacted_boxes": total_boxes,
        "categories": dict(sorted(total_counts.items())),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Locally redact sensitive data from PDFs/images (flattening all text)."
    )
    parser.add_argument("input", nargs="?", help="Input PDF/image path.")
    parser.add_argument("-o", "--output", help="Output redacted file path.")
    parser.add_argument("--dpi", type=int, default=200, help="OCR/PDF render DPI (default: 200).")
    parser.add_argument("--padding", type=int, default=4, help="Extra black padding in pixels (default: 4).")
    parser.add_argument("--lang", default=None, help="Tesseract languages (e.g. eng+dan+ita).")
    parser.add_argument("--terms-file", default=str(DEFAULT_TERMS_FILE), help="File with custom sensitive terms.")
    parser.add_argument("--extra-term", action="append", default=[], help="Extra sensitive term (repeatable).")
    parser.add_argument("--batch-inbox", action="store_true", help="Process all files in documents_inbox/ -> documents_clean/.")
    parser.add_argument("--json", action="store_true", help="Output JSON.")
    args = parser.parse_args()

    lang = args.lang or detect_ocr_langs()
    terms_path = Path(args.terms_file) if args.terms_file else None
    custom_terms = load_custom_terms(terms_path, args.extra_term)

    results: List[Dict[str, object]] = []
    if args.batch_inbox:
        INBOX_DIR.mkdir(parents=True, exist_ok=True)
        CLEAN_DIR.mkdir(parents=True, exist_ok=True)
        files = sorted(
            p for p in INBOX_DIR.iterdir()
            if p.is_file() and p.suffix.lower() in SUPPORTED_EXTS
        )
        for src in files:
            dst = CLEAN_DIR / f"{src.stem}_CLEAN.pdf"
            results.append(process_file(src, dst, lang=lang, custom_terms=custom_terms, dpi=args.dpi, padding=args.padding))
    else:
        if not args.input:
            parser.error("Provide an input file or use --batch-inbox.")
        src = Path(args.input).expanduser().resolve()
        if args.output:
            dst = Path(args.output).expanduser().resolve()
        else:
            CLEAN_DIR.mkdir(parents=True, exist_ok=True)
            dst_ext = ".pdf" if src.suffix.lower() == ".pdf" else src.suffix.lower()
            dst = CLEAN_DIR / f"{src.stem}_CLEAN{dst_ext}"
        results.append(process_file(src, dst, lang=lang, custom_terms=custom_terms, dpi=args.dpi, padding=args.padding))

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        if not results:
            print("No files found in inbox.")
        for r in results:
            cats = r["categories"]
            cat_str = ", ".join(f"{k}: {v}" for k, v in cats.items()) if cats else "none detected — visual check recommended"
            print(
                f"OK | pages: {r['pages']} | OCR lang: {r['lang']} | "
                f"redacted boxes: {r['redacted_boxes']} ({cat_str}) -> {r['output']}"
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
