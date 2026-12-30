# Privacy & Document Redaction Guide

**Golden rule:** Always remove personal identifiers **before** archiving a financial document or passing it to an AI workflow.

## What Should Be Redacted?
- National ID numbers (SSN, CPR, Codice Fiscale, NIN, etc.)
- Bank account numbers & IBANs (keep only the last 2–4 digits if you need to tell accounts apart)
- Credit/debit card numbers
- Full home address (optional, recommended)
- Personal phone numbers & email addresses
- Customer portal passwords, recovery codes, or one-time login links
- Tax/VAT numbers or family members' full names (via custom terms list)

---

## Choose Your Redaction Method

### Option 1: Smartphone (Fastest for Beginners)
Great if you receive paper letters and snap a photo:
1. Open the photo or PDF in your phone's editor or a trusted redaction app.
2. Cover sensitive fields with **solid black rectangles** (never semi-transparent highlighters — they can often be reversed!).
3. **Flatten the result:** take a screenshot or export as a **new JPG/PNG or flattened PDF** so no hidden selectable text remains underneath the black boxes.

### Option 2: PC / Mac
Use a dedicated local PDF tool with a **true Redact & Flatten** feature (not just drawing black shapes on top of selectable text!). Verify afterwards by trying to select and copy text from the redacted area — nothing should copy out.

### Option 3: Built-In Offline Script (`scripts/redact_document.py`)
Best for power users or recurring workflows:
- Runs **100% locally** on your machine — **zero AI, zero tokens, zero internet calls**.
- Converts PDF pages to images (`pdftoppm`), runs offline OCR (`tesseract`), detects sensitive patterns across full lines (including numbers split across spaces), draws solid black boxes, and saves a **flattened image-based PDF**.
- Prints **only category counts** (never the actual sensitive values).

Quick example:
```bash
python3 scripts/redact_document.py input_bill.pdf -o documents_clean/input_bill_CLEAN.pdf
```

You can also add custom words (full names, employer ID, street address, landlord name) inside `.secrets/sensitive_terms.txt` using [`templates/sensitive_terms.example.txt`](../templates/sensitive_terms.example.txt).

---

## Common Dangerous Mistakes to Avoid

| Mistake | Why It's Dangerous | Safe Habit |
| --- | --- | --- |
| Drawing a black box in a normal PDF viewer without flattening | The real text is **still underneath** and easily copied or read by AI | Always convert to an image-based / flattened PDF |
| Using a semi-transparent marker/highlighter | Brightness/contrast adjustments can reveal the text | Use 100% opaque solid black |
| Blindly trusting automated OCR on blurry photos | OCR can miss rotated, faint, or handwritten sensitive numbers | Visually inspect files that report `0` redacted boxes |
| Committing `.secrets/` or real PDFs to GitHub | Public repos stay indexed permanently even if you delete later | Keep personal archives outside Git and double-check `.gitignore` |
| Sharing login credentials or full API keys in chat | Anyone with chat access or logs could reuse them | Store secrets in a proper Vault with read-only scopes |
