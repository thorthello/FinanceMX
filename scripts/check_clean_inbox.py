#!/usr/bin/env python3
"""
check_clean_inbox.py - Lightweight check script for scheduled agent routines.

Checks whether there are clean redacted files ready in documents_clean/ that are
NOT already waiting for human visual review (awaiting_user: true in watcher state).
- Nothing pending: prints {"wakeAgent": false} -> zero tokens wasted.
- At least one file ready: prints {"wakeAgent": true, "count": N}.
"""

import json
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = Path(os.environ.get("FINANCEMX_CLEAN_DIR", str(BASE_DIR / "documents_clean")))
STATE_FILE = BASE_DIR / ".secrets" / "watcher_state.json"
SUPPORTED_EXTS = {".pdf", ".png", ".jpg", ".jpeg", ".webp"}


def awaiting_outputs() -> set:
    if not STATE_FILE.is_file():
        return set()
    try:
        data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        processed = data.get("processed", {}) if isinstance(data, dict) else {}
        return {
            str(entry.get("output"))
            for entry in processed.values()
            if isinstance(entry, dict) and entry.get("awaiting_user") and entry.get("output")
        }
    except Exception:
        return set()


def main() -> int:
    waiting = awaiting_outputs()
    pending = []
    if CLEAN_DIR.is_dir():
        pending = sorted(
            p.name for p in CLEAN_DIR.iterdir()
            if p.is_file()
            and p.suffix.lower() in SUPPORTED_EXTS
            and p.name not in waiting
        )
    if pending:
        print(json.dumps({"wakeAgent": True, "count": len(pending)}))
    else:
        print(json.dumps({"wakeAgent": False}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
