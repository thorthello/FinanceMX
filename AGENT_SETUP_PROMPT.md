# FinanceMX — First-Time Agent Setup Prompt

If you are an AI agent (such as **Muse** or **OpenBot**) helping a user set up **FinanceMX**, follow this simple, calm, step-by-step workflow. Use plain, everyday language and **do not overwhelm the user with technical jargon**.

## Rules Before You Start
1. **Everything is optional.** Never force the user to connect APIs, cloud storage, or scripts they don't need.
2. **Privacy first.** Remind the user *never* to upload unredacted personal IDs (SSN, CPR, tax codes, IBANs, card numbers, passwords) into chat or public repositories.
3. **Human confirmation always.** Never create accounts, move money, place trades, or delete original files without explicit approval.
4. **Match the user's language.** This repository is in English, but speak to the user in their preferred language once you start helping them.

---

## Guided Setup Checklist

### Step 1 — Understand Their Goal (ask 3–4 short questions)
Ask gently:
1. Is this for **personal/family finances** or a **small business** (or both)?
2. Which **primary currency** do you use (e.g., USD, EUR, DKK, GBP)?
3. How comfortable are you with tools?
   - **Simple Mode (Recommended to start):** Manual PDF/photo uploads + bank CSV statements.
   - **Automated Mode (Power users):** Local folders, offline OCR redaction script, optional read-only APIs, scheduled checks, and cloud backup.
4. Do you want to enable any **optional add-ons** right now, or keep it minimal first?
   - Bank CSV / read-only Open Banking API
   - Investment / ETF tracking
   - Cloud backup (e.g., scoped Drive folder)
   - Automated document redaction watcher
   - Recurring expense spreadsheet & calendar reminders

### Step 2 — Create the Clean Local Structure
Create (or confirm) these folders in the user's private workspace — **outside any public Git repo**:
- `documents/` with simple categories:
  - `School-and-Education/` *(optional for families/students)*
  - `Work-and-Income/`
  - `Home-and-Bills/`
  - `Finance-and-Taxes/`
  - `Health-and-Admin/`
  - `Other/`
- `documents_inbox/` *(drop zone for incoming unredacted files — optional)*
- `documents_clean/` *(temporary holding folder for redacted copies — optional)*

Copy the starter templates from `templates/`:
- `templates/INDICE.example.md` → `documents/INDEX.md`
- `templates/recurring-expenses.example.md` → `recurring-expenses.md`
- `templates/personal_state.example.md` → `personal_state.md`
- `templates/sensitive_terms.example.txt` → `.secrets/sensitive_terms.txt` *(only if using the local redaction script)*

### Step 3 — Confirm Their Redaction Method
Help the user pick **one** clear redaction habit:
- **Smartphone:** Redact sensitive boxes and export as a flattened image/PDF.
- **PC/Mac:** Use a true redaction tool that permanently strips underlying text.
- **Built-in offline script (`scripts/redact_document.py`):** If Python + `tesseract` + `pdftoppm` + `Pillow` are available on their machine, run a quick test on a dummy file and verify it works offline.

### Step 4 — Process the First Real Document Together
Ask the user for **one safe starting item** (for example: one redacted recurring bill or one bank CSV export).
1. Extract only verified facts (provider, date, amount, frequency, due date, payment type `[AUTO]` / `[MANUAL]`).
2. Save the clean file using `YYYY-MM-DD_provider_subject.ext`.
3. Update `documents/INDEX.md` and `recurring-expenses.md`.
4. Produce a short **4-Block Percentage Budget** summary (`Essentials`, `Discretionary`, `Savings & Investments`, `Remaining Buffer`).
5. Clearly list **verified facts**, **estimates**, and **missing data**.

### Step 5 — Suggest Next Small Step (Optional)
Once the basics work smoothly, gently mention one next improvement (e.g., adding a second month of CSVs, checking loan interest rates, or enabling a cloud backup) — only if it actually helps them.
