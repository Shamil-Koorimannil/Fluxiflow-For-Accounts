# 01 - Product Requirements (PRD)

Status: **Draft v0.1** (finalized in task T0.1)

## 1. Vision
A simple accounting app for multi-brand businesses. Anyone on the team can see how the business is doing, add invoices, bills and expenses, and download reports in seconds. Underneath, it is a real double-entry system that an accountant trusts.

**Positioning:** "Zoho Books, but less complicated." Fewer modules, fewer fields, plain language, faster flows.

## 2. Business context (from the product owner)
- Today: **one legal entity** with several **sub-brands** and **departments**.
- Sub-brands transact in **different currencies**.
- Sub-brands will **become separate legal entities later**. The design must make that split cheap (see domain model section 14).
- Built primarily with AI coding agents (Codex and others), so specs must be explicit and testable.

## 3. Personas
| Persona | Needs | Typical actions |
|---|---|---|
| Owner / Manager | Quick answers | Opens dashboard, downloads P&L, checks who owes money |
| Staff / Bookkeeper | Fast data entry | Creates invoices, records expenses and payments, uploads receipts |
| Accountant | Control and correctness | Journals, chart of accounts, reconciliation, period close, audit trail |
| Viewer / Auditor | Read-only | Views reports and transactions |

## 4. Scope

### MVP (v1)
- Single entity, multiple **brands** and **departments** (as dimensions), multi-currency documents
- Sales: customers, items, quotes, invoices (PDF + email), payments received, credit notes, recurring invoices, reminders
- Purchases: vendors, bills, payments made, vendor credits, expenses with receipts, purchase orders, recurring
- Banking: bank/cash/card accounts, transfers, statement import, categorization, reconciliation
- Accounting: chart of accounts, manual journals (Accountant mode), taxes, FX (realized), periods and locking, audit log
- Reports: Dashboard, P&L, Balance Sheet, Cash Flow, AR/AP aging, sales/expense/tax summaries, trial balance, general ledger, department P&L, simple budgets; all exportable to PDF/Excel/CSV
- Onboarding wizard, CSV import (including Zoho Books exports)
- Roles: Owner/Admin, Accountant, Staff, Viewer

### v1.1 / post-MVP (market-dependent, each needs its own spec)
Country tax pack (GST/VAT returns), e-invoicing, customer portal and online payments, public API and webhooks, approval workflows, receipt OCR with AI, bank feeds, inventory, fixed assets, cash-basis reporting.

### v2: Multi-entity split
Entity switcher and scoped roles, intercompany transactions, unrealized FX revaluation, consolidation, and the **split migration tool**.

## 5. Non-goals (for now)
Payroll, full inventory/warehouse management, project time tracking, CRM, marketplace/app store, custom scripting/workflow engine, template designer beyond logo/colors/text.

## 6. Success metrics
| Metric | Target |
|---|---|
| Create an invoice | <= 60 s |
| Record an expense | <= 15 s |
| Find and download any report | <= 3 clicks |
| Dashboard load (seed data) | < 2 s |
| Ledger integrity checks | 100% pass, nightly |
| New user completes onboarding | <= 5 min |

## 7. Key assumptions
- Web app, responsive (mobile-friendly for dashboard, quick expense, report viewing). No native app in v1.
- One group (tenant) per deployment initially; the model supports many groups (SaaS) later.
- Accrual accounting basis in v1.
- Base/functional currency is an entity setting; brands may default to other currencies for documents.

## 8. Glossary
- **Group**: top-level tenant (the company/owner).
- **Entity**: a set of books (legal entity). v1 has one.
- **Brand**: a sub-brand; a required dimension on every ledger line.
- **Department**: an optional dimension on ledger lines.
- **Functional currency**: the entity's books currency. **Reporting currency**: the group's consolidated currency. **Transaction currency**: the currency on a document.
- **Posting**: writing a balanced journal to the ledger.
- **Reverse-and-repost**: how an edit of a posted document is applied.

## 9. Open items
See `docs/open-questions.md`.
