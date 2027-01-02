<div align="center">

![FinanceMX Banner](assets/financemx-banner.png)

# FinanceMX

**One calm, unified hub for your personal or small business finances — built to work with your own AI Agent.**

[![Status: Beta](https://img.shields.io/badge/status-beta-amber.svg)](#beta-status--feedback)
[![License: AGPL v3](https://img.shields.io/badge/license-AGPL--3.0-blue.svg)](LICENSE)
[![Privacy: Local-First](https://img.shields.io/badge/privacy-local--first-2E9E7A.svg)](docs/PRIVACY_AND_REDACTION.md)

</div>

---

## Why FinanceMX?

Keeping track of your money today is harder than it should be. Your financial life is scattered across employers, banks, tax offices, brokers, utility providers, messaging apps, and subscriptions — and even when you reach out for help, frontline support and advisory staff often give inconsistent, incomplete, or outdated information due to fragmented internal systems and human error.

**FinanceMX** brings everything together into **one single, monolithic system** inside your personal AI agent (such as **Muse** or **OpenBot**), so you can actually understand, verify, and improve your finances as a whole — not just one isolated bill at a time.

One major advantage is getting analysis tailored to **your own country** — comparing local laws, tax rules, benefit systems, and practical advice. To do this reliably, it is essential to use a **mid-to-high capability AI model with a medium thinking level** and strong general knowledge (for example: **Gemini, ChatGPT, Claude, Qwen, Muse**, or equivalent models).

- **Start simple, grow when you want:** designed so anyone (even your parents or a small business owner) can start in minutes with zero coding. When you feel comfortable, you can turn on more advanced modules and automations — all supported by the exact same structure.
- **Nothing is mandatory:** some modules are **recommended**, others are **optional**. You decide how deep you want your agent's analysis to go.

> ### ⚠️ Beta Status & Feedback
> FinanceMX is currently in **Beta** and under active improvement. Things may evolve as we refine workflows and documentation.
>
> Found a bug, have a question, or want to suggest a better idea? Please **[open an Issue on GitHub](../../issues)** — every bit of feedback helps make it simpler and safer for everyone.

---

## ✨ What FinanceMX Does (Core Features)

Every function below is designed to stay clear, verifiable, and grounded in your real numbers:

- 📊 **4-Block Percentage Budget Analysis** — Breaks your income down into 4 simple percentages (*Essentials*, *Discretionary*, *Savings & Investments*, and *Remaining Buffer / Goals*) so your budget stays useful even when your income changes. Whenever you want the full breakdown, just ask your agent and you immediately get **all the real numbers** behind every percentage.
- 🧾 **Document Intake & Smart Archiving** — Organizes payslips, tax notices, contracts, bills, and receipts into clean folders with a searchable `INDEX.md` (date, category, summary, keywords, and due dates).
- 🔒 **Local-First Document Redaction** — Removes sensitive personal data (IDs, SSN/CPR/tax codes, IBANs, card numbers, phone numbers, emails, and custom terms) *before* files enter your archive, flattening PDFs so no hidden text remains underneath black boxes. Built with a **privacy-by-design** approach aligned with GDPR data-minimization principles.
- 🔍 **Cross-Checking Against Real Transactions** — Compares every contract, loan, or subscription against your actual bank statements to catch **silent price increases**, **double charges**, **missed due dates**, or **unexpected fees and interest**.
- 🔁 **Recurring Expense Tracking** — Maintains a single master list of fixed and periodic costs (monthly, quarterly, yearly) clearly tagged as `[AUTO]`, `[MANUAL]`, or `[TO CHECK]`.
- 🏦 **Bank & Debt Reality Check** — Reviews loan interest rates, repayment plans, and cash buffers so you can spot expensive debt first instead of guessing.
- 📈 **Long-Term Savings & ETF Monitoring** — Tracks savings plans, regular automated contributions (DCA/PAC), portfolio holdings, fees, rebalancing, cost reduction, and simple performance charts (PNG images rather than messy text blocks). Strictly **not** for trading, day trading, or speculative trading.
- ⚖️ **Fact vs. Estimate Separation & Live Rule Lookup** — Always distinguishes *verified facts* (from real statements/documents) from *estimates* and *missing data*, and pulls **up-to-date official rules, rates, and newly introduced systems** at every analysis so you know what is confirmed and what still needs checking.
- 🛡️ **Human-in-the-Loop Safety** — Your agent prepares summaries, checklists, and drafts — it **never** moves money, places trades, signs contracts, or deletes important originals without your explicit confirmation.

---

## 🧩 Optional & Add-On Modules

You do **not** need any of these to get value from FinanceMX. Turn them on only if and when they genuinely save you time:

| Module | What It Adds | Requirement |
| --- | --- | --- |
| 🏦 **Bank API (Read-Only)** | Pulls recent balances and transactions automatically (e.g., via Open Banking / PSD2 providers like Enable Banking) | Optional — CSV export works great too |
| 📈 **Broker / Investment API (Read-Only)** | Checks live holdings, valuations, and dividend/fee history (e.g., Saxo OpenAPI or similar read-only feeds) | Optional — monthly statements work too |
| ☁️ **Encrypted Scoped Cloud Backup (AES-256)** | Packs your redacted archive and local finance files into a single **AES-256 encrypted `.7z` archive** (encrypting both contents and filenames) inside a scoped cloud folder via `rclone` — keeping no sensitive personal data in plaintext online, while remaining **easy to open on any device or OS with no technical expertise** | Optional — local backup is fine |
| 📥 **Automated Inbox / Messaging Watcher** | Watches a local folder (or read-only chat attachment folder) and runs local redaction automatically in the background | Optional — manual drop-in works fine |
| 📅 **Calendar Reminders** | Adds upcoming tax, contract, or bill due dates to your calendar | Optional |
| 📑 **Spreadsheet Sync** | Mirrors your recurring expenses or transaction summaries into Google Sheets / Excel | Optional |
| 🖼️ **Visual PNG Charts** | Generates clean PNG charts for ETFs, expenses, or debt trends with automatic file rotation | Optional |

See **[docs/OPTIONAL_MODULES.md](docs/OPTIONAL_MODULES.md)** for full details and trade-offs.

---

## 🚀 Simple Step-by-Step Setup Guide

Think of setup as a **guided conversation with your AI Agent**. You do not need to read code or configure everything on day one.

### Step 1 — Install Your AI Agent
Install and open your personal AI agent (for example, **Muse** for an easy start, or **OpenBot** if you run a dedicated local machine/server).

### Step 2 — Share This Repository With Your Agent
Paste the link to this GitHub repository into your agent's chat and say:

> *"Read `AGENT_SETUP_PROMPT.md` from this repository and help me set up FinanceMX step by step."*

### Step 3 — Choose What You Want (and What to Skip)
Your agent will ask a few simple questions in plain language:
- Are you tracking **personal/family** finances or a **small business**?
- Which **currency** and **document categories** do you need?
- Do you want **Essential mode only** (documents + CSVs) or any **optional add-ons** (bank API, cloud backup, automated watcher, charts)?

### Step 4 — Set Up Document Redaction *(Strongly Recommended)*
Before feeding bank letters, payslips, tax forms, or contracts into any AI workflow, **always redact sensitive personal details first**. You can choose the method that fits you best:
1. **On your smartphone:** use a built-in markup/blackout tool or dedicated redaction app *(make sure you export a flattened image/PDF, not a layered PDF where text can still be copied!)*.
2. **On your PC/Mac:** use a reliable local PDF redaction tool that permanently removes underlying text.
3. **Built-in local script (recommended for power users):** use [`scripts/redact_document.py`](scripts/redact_document.py) — it runs **100% offline** with zero AI calls, blacks out detected IDs/IBANs/emails/phones/custom terms, and flattens every page into a clean image-based PDF.

See **[docs/PRIVACY_AND_REDACTION.md](docs/PRIVACY_AND_REDACTION.md)** before archiving your first real document.

### Step 5 — Add Your First Data & Get Your First Overview
This is where you put your agent to work. You can start small — just one **redacted** bank statement (CSV or PDF) and 1–3 recurring bills or contracts — and expand over time. The broader and more complete your documentation is, the better your agent can perform a true **360-degree review** to spot inconsistencies, hidden costs, and concrete improvements across your entire financial life.

Useful documents to include (all **redacted** first):
- **Income & banking:** payslips, monthly bank statements (CSV/PDF or read-only direct API), savings plans, and loan agreements
- **Home & utilities:** rent/mortgage contracts, heating, electricity, water, internet, and phone bills
- **Recurring & everyday life:** subscriptions, payment slips, vehicle/car contracts, insurance policies, and daily spending exports

Ask your agent to:
- Archive them using **[docs/DOCUMENT_ARCHIVE_GUIDE.md](docs/DOCUMENT_ARCHIVE_GUIDE.md)**
- Update your recurring expenses table
- Give you your first **[4-Block Percentage Budget](docs/FOUR_BLOCK_BUDGET.md)** snapshot

That's it — you now have a working FinanceMX system!

---

## ⚠️ Important Notes, Risks & Things to Watch Out For

Please read these carefully — they protect your money and your privacy:

- **Never commit personal data or secrets to GitHub.** Do **not** upload real PDFs, bank CSVs, `.secrets/`, API keys, OAuth tokens, or `rclone.conf`. Our `.gitignore` blocks common sensitive files, **but always double-check before pushing**.
- **OCR redaction is not infallible.** Automated redaction (`redact_document.py`) can miss handwritten notes, unusual layouts, low-resolution photos, or rotated scans. **If a file shows `0` redacted boxes or still has readable text, do a quick visual check yourself before storing or sharing it.**
- **Redacted copies inside cloud AI chats are still read by that AI provider.** Redaction removes your identity markers (SSN/CPR, IBAN, phone, email), which greatly reduces risk — still, decide consciously what financial figures you are comfortable sharing with your chosen AI provider.
- **Read-only access only.** Whenever connecting bank or broker APIs, **always enable read-only / view-only permissions**. Never grant payment, transfer, or trading permissions to an agent or script.
- **Store credentials in a secure Vault, never in chat or markdown files.** Never paste passwords, recovery codes, or raw private keys into plain text notes or public issues.
- **AI can make mistakes.** Always verify important numbers (tax figures, debt payoffs, investment fees, contract cancellation dates) directly against the official bank or government document.
- **Not financial, tax, or legal advice.** FinanceMX is an organizational and analytical toolkit. You stay 100% responsible for your financial decisions.
- **Back up what matters.** Keep at least one offline/local backup of your clean archive and recurring expenses table.

---

## 📁 What's Inside This Repository

```text
FinanceMX/
├── README.md                        # You are here
├── AGENT_SETUP_PROMPT.md            # Guided first-time setup prompt for your AI Agent
├── LICENSE                          # GNU AGPL v3.0
├── .gitignore                       # Blocks secrets, real PDFs, CSVs, and personal archives
├── .env.example                     # Safe template for optional API settings
├── assets/
│   └── financemx-banner.png         # Project banner
├── docs/
│   ├── FOUR_BLOCK_BUDGET.md         # The 4-block percentage budgeting method
│   ├── DOCUMENT_ARCHIVE_GUIDE.md    # Folder categories, naming rules, and INDEX.md
│   ├── PRIVACY_AND_REDACTION.md     # Smartphone, PC, and offline script redaction guide
│   └── OPTIONAL_MODULES.md          # Optional APIs, cloud backups, watchers, and charts
├── templates/
│   ├── INDEX.example.md             # Empty starter index for your archive
│   ├── recurring-expenses.example.md# Clean example recurring expenses table
│   ├── sensitive_terms.example.txt  # Template for custom words/names to redact
│   └── personal_state.example.md    # Active deadlines and priorities note
└── scripts/
    ├── README.md                    # Plain-English guide to optional local scripts
    ├── redact_document.py           # 100% offline PDF/image redactor (zero AI, zero network)
    ├── check_clean_inbox.py         # Lightweight trigger script for clean-folder routines
    └── watch_inbox.py               # Optional background folder watcher
```

---

## 📜 License

FinanceMX is free and open-source software licensed under the **[GNU Affero General Public License v3.0 (AGPL-3.0)](LICENSE)**.

You are free to use, study, share, and modify it for personal or small business use — and if you distribute a modified version or run it as a public network service, you must share your source modifications under the same AGPL-3.0 license.
