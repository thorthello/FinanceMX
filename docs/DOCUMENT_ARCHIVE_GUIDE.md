# Document Archive Guide

Keeping documents organized in one consistent structure lets both **you** and **your AI Agent** find any contract, bill, or tax notice in seconds.

## Recommended Categories

Create these folders inside a private `documents/` directory (never committed to a public GitHub repo):

- `School-and-Education/` — Tuition, courses, student loans, education contracts
- `Work-and-Income/` — Employment contracts, payslips, freelance invoices, pension letters
- `Home-and-Bills/` — Lease/mortgage, electricity, heating, water, internet, phone plans
- `Finance-and-Taxes/` — Redacted bank statements (CSV/PDF), tax assessments, brokerage summaries, debt plans
- `Health-and-Admin/` — Insurance policies, official letters, warranties, bureaucracy
- `Other/` — Anything useful that does not fit cleanly above

*(Small businesses can add folders like `Clients/`, `Suppliers/`, or `VAT-and-Payroll/` if helpful.)*

## Naming Convention

Use this clean, sortable format:

```text
YYYY-MM-DD_provider_subject.ext
```

Examples:
- `2026-12-01_city-power_electricity-bill.pdf`
- `2026-11-30_employer_payslip-november.pdf`
- `2026-12-31_main-bank_annual-statement.csv`

**Rules for filenames:**
- Never put sensitive IDs (SSN, CPR, tax code, IBAN, account numbers) in filenames.
- Use lowercase words separated by hyphens (`-`) and avoid special characters.
- Always archive the **redacted** copy, never the raw unredacted original.

## Maintaining `INDEX.md`

Every time a document is added, add one row to `documents/INDEX.md` (see starter template in [`templates/INDICE.example.md`](../templates/INDICE.example.md)):
- **Date**
- **Category**
- **Filename**
- **Short Summary / Keywords**
- **Due Date** (if any)

## Cross-Checking Habit

Whenever you archive a new contract or recurring bill:
1. Check if it already exists in `recurring-expenses.md`.
2. Mark whether it is paid `[AUTO]`, `[MANUAL]`, or `[TO CHECK]`.
3. Cross-check against your latest bank CSV/statement to verify the **real charged amount** matches the contract.
