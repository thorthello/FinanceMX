#!/usr/bin/env python3
"""
watch_inbox.py - Optional local watcher for incoming financial documents.

Monitors a local inbox folder (e.g. documents_inbox/) and optionally an extra
attachment folder (e.g. a read-only messaging inbox). For each new PDF or image,
it runs scripts/redact_document.py 100% locally (zero AI, zero network) and saves
the flattened clean copy into documents_clean/.

Files where 0 sensitive boxes are detected are flagged with CHECK_VISUAL so you
can review them before removing any original.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_INBOX_DIR = Path(os.environ.get("FINANCEMX_INBOX_DIR", str(BASE_DIR / "documents_inbox")))
DEFAULT_OUT_DIR = Path(os.environ.get("FINANCEMX_CLEAN_DIR", str(BASE_DIR / "documents_clean")))
DEFAULT_STATE_FILE = BASE_DIR / ".secrets" / "watcher_state.json"
DEFAULT_LOG_FILE = BASE_DIR / "scratch" / "watcher.log"
REDACT_SCRIPT = BASE_DIR / "scripts" / "redact_document.py"

SUPPORTED_EXTS = {".pdf", ".png", ".jpg", ".jpeg", ".webp"}


def log(msg: str, log_file: Path) -> None:
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    try:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        with log_file.open("a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


def load_state(state_file: Path) -> Dict[str, dict]:
    if not state_file.is_file():
        return {"processed": {}}
    try:
        data = json.loads(state_file.read_text(encoding="utf-8"))
        if isinstance(data, dict) and isinstance(data.get("processed"), dict):
            return data
    except Exception:
        pass
    return {"processed": {}}


def save_state(state_file: Path, state: Dict[str, dict]) -> None:
    state_file.parent.mkdir(parents=True, exist_ok=True)
    tmp = state_file.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.chmod(tmp, 0o600)
    tmp.replace(state_file)


def wait_for_stable_file(path: Path, wait_s: float = 2.0) -> bool:
    try:
        s1 = path.stat().st_size
    except OSError:
        return False
    time.sleep(wait_s)
    try:
        s2 = path.stat().st_size
    except OSError:
        return False
    return s2 > 0 and s1 == s2


def scan_once(
    watch_dirs: List[Tuple[str, Path]],
    out_dir: Path,
    state_file: Path,
    log_file: Path,
) -> int:
    state = load_state(state_file)
    processed = state["processed"]
    out_dir.mkdir(parents=True, exist_ok=True)
    count = 0

    for label, wdir in watch_dirs:
        if not wdir.is_dir():
            continue
        for src in sorted(wdir.iterdir()):
            if not src.is_file() or src.suffix.lower() not in SUPPORTED_EXTS:
                continue
            key = f"{label}:{src.name}"
            if key in processed:
                continue
            if not wait_for_stable_file(src):
                continue

            out_name = f"{src.stem}_CLEAN.pdf"
            dst = out_dir / out_name
            log(f"Redacting {src.name} -> {out_name}", log_file)
            proc = subprocess.run(
                [sys.executable, str(REDACT_SCRIPT), str(src), "-o", str(dst), "--json"],
                capture_output=True,
                text=True,
            )
            if proc.returncode != 0:
                log(f"ERROR redacting {src.name}: {proc.stderr.strip()}", log_file)
                continue

            info = json.loads(proc.stdout)[0]
            boxes = int(info.get("redacted_boxes", 0))
            needs_check = boxes == 0
            processed[key] = {
                "output": out_name,
                "redacted_boxes": boxes,
                "status": "CHECK_VISUAL" if needs_check else "CLEAN",
                "awaiting_user": needs_check,
                "processed_at": datetime.now().isoformat(timespec="seconds"),
            }
            save_state(state_file, state)
            log(
                f"Done {src.name}: boxes={boxes}, status={processed[key]['status']}",
                log_file,
            )
            count += 1

    return count


def main() -> int:
    parser = argparse.ArgumentParser(description="Watch inbox folder and redact documents locally.")
    parser.add_argument("--inbox", default=str(DEFAULT_INBOX_DIR), help="Primary inbox folder.")
    parser.add_argument("--extra-dir", action="append", default=[], help="Optional extra folder to watch.")
    parser.add_argument("--out", default=str(DEFAULT_OUT_DIR), help="Clean output folder.")
    parser.add_argument("--interval", type=int, default=10, help="Polling interval in seconds.")
    parser.add_argument("--once", action="store_true", help="Scan once and exit.")
    args = parser.parse_args()

    watch_dirs = [("inbox", Path(args.inbox))]
    for idx, extra in enumerate(args.extra_dir, start=1):
        watch_dirs.append((f"extra{idx}", Path(extra)))

    out_dir = Path(args.out)
    if args.once:
        scan_once(watch_dirs, out_dir, DEFAULT_STATE_FILE, DEFAULT_LOG_FILE)
        return 0

    log(f"Watching {len(watch_dirs)} folder(s) every {args.interval}s", DEFAULT_LOG_FILE)
    while True:
        try:
            scan_once(watch_dirs, out_dir, DEFAULT_STATE_FILE, DEFAULT_LOG_FILE)
        except Exception as exc:
            log(f"ERROR in loop: {exc}", DEFAULT_LOG_FILE)
        time.sleep(args.interval)


if __name__ == "__main__":
    sys.exit(main())
