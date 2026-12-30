# Optional Local Scripts

These scripts are **100% optional** and designed for users who want automated, offline document redaction and background inbox monitoring on their own computer or home server.

> If you are starting in **Simple Mode** (for example, inside Muse), you can skip this folder completely and simply redact files on your phone or PC before uploading them.

## Scripts Overview

| Script | Purpose | Dependencies |
| --- | --- | --- |
| `redact_document.py` | **100% offline** PDF/image redactor. Detects IDs (SSN, CPR, Codice Fiscale), IBANs, cards, emails, phone numbers, and custom terms, draws solid black boxes, and flattens every page into an image-based PDF (no hidden selectable text). Zero AI calls, zero network access. | Python 3, `Pillow`, `tesseract`, `poppler-utils` (`pdftoppm`) |
| `watch_inbox.py` | Optional background watcher for `documents_inbox/` (and optionally a read-only messaging attachment folder). Automatically runs `redact_document.py` on new files and writes clean copies to `documents_clean/`. | Python 3 + `redact_document.py` |
| `check_clean_inbox.py` | Lightweight trigger script for scheduled agent routines. Prints `{"wakeAgent": false}` when nothing new is ready (zero wasted AI tokens) and ignores files marked `awaiting_user: true`. | Python 3 (stdlib only) |

## Quick Usage

### Redact a single PDF or photo
```bash
python3 scripts/redact_document.py my_bill.pdf -o documents_clean/my_bill_CLEAN.pdf
```

### Batch-redact everything in `documents_inbox/`
```bash
python3 scripts/redact_document.py --batch-inbox
```

### Add custom words to redact (names, addresses, company IDs)
Copy [`templates/sensitive_terms.example.txt`](../templates/sensitive_terms.example.txt) to `.secrets/sensitive_terms.txt` and add one term per line. Never commit `.secrets/`.

## Safety Note
Automated OCR can occasionally miss rotated, handwritten, or blurry text. Always visually inspect any file where `redact_document.py` reports **`0` redacted boxes** before archiving or sharing it.
