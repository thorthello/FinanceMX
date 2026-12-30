# Optional & Add-On Modules

You **never** have to install everything at once. Start with **Essential Mode** (redacted documents + CSV exports), and only add a module when it saves you real time every month.

## 1. Essential Mode (Recommended Starting Point)
- Folder structure (`documents/`) + `INDEX.md`
- `recurring-expenses.md` table
- Manual redacted PDF/photo uploads + periodic bank CSV export
- 4-Block Percentage Budget review with your Agent

**Pros:** Zero setup friction, zero API keys, works anywhere (including Muse on a laptop or phone).

---

## 2. Optional: Read-Only Bank API (Open Banking / PSD2)
- Automatically fetches recent balances, booked transactions, and pending items instead of manually downloading CSV files.
- Example approach: PSD2 aggregators (like Enable Banking) using local signed keys stored strictly inside `.secrets/`.
- **Safety rule:** Request **read-only** access only. Never store payment-initiation permissions.

## 3. Optional: Read-Only Broker / Investment API
- Automatically checks ETF/stock positions, cash balances, fees, and dividends.
- Example approach: broker OpenAPI with OAuth tokens stored locally (`chmod 600`) or in your Agent's secure Vault.
- **Safety rule:** Disable trading/order placement scopes completely.

## 4. Optional: Scoped Cloud Backup
- Syncs your **already-redacted** `documents/` folder to a dedicated cloud folder (for example, using `rclone` restricted strictly to a single `Agent` folder ID).
- **Safety rule:** Never upload `.secrets/`, `rclone.conf`, OAuth tokens, or unredacted inbox files to the cloud backup.

## 5. Optional: Automated Local Inbox Watcher
- Uses [`scripts/watch_inbox.py`](../scripts/watch_inbox.py) to watch a local drop folder (or a read-only messaging attachment folder).
- Runs `scripts/redact_document.py` automatically when a new file arrives, and puts the flattened copy in `documents_clean/`.
- Pair with [`scripts/check_clean_inbox.py`](../scripts/check_clean_inbox.py) so a scheduled routine only wakes your Agent when a new clean file is actually waiting (**zero wasted tokens when empty**).
- **Smart pause for visual check:** If a file triggers `0` redacted boxes, the watcher marks it `awaiting_user: true` and notifies you once — no repeated spam while you're at work or school.

## 6. Optional: Visual PNG Charts
- Generates simple, mobile-friendly PNG charts (using Python's `Pillow` library — no heavy frameworks needed) for ETF comparisons, spending breakdowns, or interest rate history.
- Keep automatic rotation (e.g., max 10 most recent generated chart copies) so disk space stays clean.

## 7. Optional: Calendar & Spreadsheet Sync
- Mirror your master `recurring-expenses.md` table to Google Sheets / Excel for quick visual browsing.
- Add important due dates (tax deadlines, loan payments, contract notice periods) to your calendar — ask your Agent to draft them first before saving.
