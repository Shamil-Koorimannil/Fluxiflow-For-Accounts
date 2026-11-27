# Task status

Update the Status column as work moves: `Todo` -> `In progress` -> `In review` -> `Done` (or `Blocked`). Add the PR link and notes.

Total tasks: 82


## Phase 0: Foundation and spec

| ID | Title | Type | Depends on | Status | PR | Notes |
|---|---|---|---|---|---|---|
| T0.1 | Finalize PRD and open questions | Human | none | Todo | | |
| T0.2 | Accountant review of the domain model | Human (accountant) | T0.1 | Todo | | |
| T0.3 | Monorepo scaffold | Agent | none | Blocked | | Fresh-clone verification needs Make, Docker Compose and package access. PR needs a Git remote. |
| T0.4 | CI and pre-commit | Agent | T0.3 | Todo | | |
| T0.5 | OpenAPI to TypeScript client pipeline | Agent | T0.3 | Todo | | |
| T0.6 | Design system | Agent | T0.3 | Todo | | |
| T0.7 | Clickable prototypes of the four key screens | Agent + human review | T0.1 | Todo | | |
| T0.8 | App shell | Agent | T0.6, T0.7 | Todo | | |

## Phase 1: Platform core

| ID | Title | Type | Depends on | Status | PR | Notes |
|---|---|---|---|---|---|---|
| T1.1 | Authentication | Agent | T0.3, T0.4 | Todo | | |
| T1.2 | Group and Entity, entity scoping | Agent + human review | T1.1 | Todo | | |
| T1.3 | Brands and Departments | Agent | T1.2 | Todo | | |
| T1.4 | Users, invites, roles and permissions | Agent + human review | T1.2 | Todo | | |
| T1.5 | Audit log | Agent | T1.2 | Todo | | |
| T1.6 | Money, currency and rounding utilities | Agent + human review | T0.3 | Todo | | |
| T1.7 | Document number sequences | Agent | T1.2, T1.3 | Todo | | |
| T1.8 | Global filter bar | Agent | T0.8, T1.3 | Todo | | |
| T1.9 | Accountant mode | Agent | T0.8, T1.4 | Todo | | |

## Phase 2: Accounting engine

| ID | Title | Type | Depends on | Status | PR | Notes |
|---|---|---|---|---|---|---|
| T2.1 | Chart of accounts and categories | Agent + human review | T1.2, T0.2 | Todo | | |
| T2.2 | Ledger schema | Agent + human review | T2.1, T1.3, T1.6 | Todo | | |
| T2.3 | Posting service | Agent + human review | T2.2, T2.4, T2.6, T1.5, T1.7 | Todo | | |
| T2.4 | Fiscal years, periods and locking | Agent | T1.2 | Todo | | |
| T2.5 | Taxes and tax engine | Agent + human review | T2.1 | Todo | | |
| T2.6 | Currencies and exchange rates | Agent + human review | T1.6, T1.2 | Todo | | |
| T2.7 | Manual journals (Accountant mode) | Agent | T2.3, T1.9 | Todo | | |
| T2.8 | Reverse-and-repost framework | Agent + human review | T2.3 | Todo | | |
| T2.9 | Opening balances | Agent | T2.3, T2.1 | Todo | | |
| T2.10 | Realized FX gain/loss | Agent + human review | T2.3, T2.6 | Todo | | |
| T2.11 | Reclassify tool | Agent | T2.8 | Todo | | |

## Phase 3: Contacts and items

| ID | Title | Type | Depends on | Status | PR | Notes |
|---|---|---|---|---|---|---|
| T3.1 | Customers and vendors | Agent | T1.3, T2.1 | Todo | | |
| T3.2 | Items and services | Agent | T2.1, T2.5 | Todo | | |
| T3.3 | CSV import/export framework | Agent | T3.1, T3.2 | Todo | | |
| T3.4 | Standard list-page pattern | Agent | T0.6, T0.8 | Todo | | |
| T3.5 | Command palette and global search | Agent | T3.1, T0.8 | Todo | | |

## Phase 4: Sales

| ID | Title | Type | Depends on | Status | PR | Notes |
|---|---|---|---|---|---|---|
| T4.1 | Invoice backend | Agent + human review | T2.3, T2.5, T2.8, T3.1, T3.2, T1.7 | Todo | | |
| T4.2 | Invoice form UI | Agent | T4.1, T0.6, T0.8, T3.1, T3.2 | Todo | | |
| T4.3 | Invoice PDF and email | Agent | T4.1, T0.4 | Todo | | |
| T4.4 | Payments received | Agent + human review | T4.1, T2.10 | Todo | | |
| T4.5 | Quotes | Agent | T4.1, T4.3 | Todo | | |
| T4.6 | Credit notes and refunds | Agent + human review | T4.1, T4.4 | Todo | | |
| T4.7 | Recurring invoices and reminders | Agent | T4.1, T4.3 | Todo | | |

## Phase 5: Purchases

| ID | Title | Type | Depends on | Status | PR | Notes |
|---|---|---|---|---|---|---|
| T5.1 | Bills (backend + UI) | Agent + human review | T2.3, T2.5, T2.8, T3.1, T3.2, T1.7 | Todo | | |
| T5.2 | Payments made and vendor credits | Agent + human review | T5.1, T2.10 | Todo | | |
| T5.3 | Quick expense | Agent | T2.3, T2.1, T1.3, T0.6 | Todo | | |
| T5.4 | Purchase orders | Agent | T5.1, T4.3 | Todo | | |
| T5.5 | Recurring bills and expenses | Agent | T5.1, T5.3, T4.7 | Todo | | |

## Phase 6: Banking

| ID | Title | Type | Depends on | Status | PR | Notes |
|---|---|---|---|---|---|---|
| T6.1 | Bank, cash and card accounts | Agent | T2.1, T1.3, T2.3 | Todo | | |
| T6.2 | Statement import | Agent | T6.1, T3.3 | Todo | | |
| T6.3 | Categorize and match | Agent | T6.2, T4.4, T5.2, T5.3 | Todo | | |
| T6.4 | Reconciliation | Agent + human review | T6.3 | Todo | | |

## Phase 7: Dashboard and reports

| ID | Title | Type | Depends on | Status | PR | Notes |
|---|---|---|---|---|---|---|
| T7.1 | Report query layer | Agent + human review | T2.3, T1.8 | Todo | | |
| T7.2 | Dashboard | Agent | T7.1, T4.1, T5.1, T0.8 | Todo | | |
| T7.3 | Report hub and export framework | Agent | T7.1, T0.6 | Todo | | |
| T7.4 | Trial balance and general ledger | Agent | T7.3 | Todo | | |
| T7.5 | Profit & Loss and Balance Sheet | Agent + human review | T7.3 | Todo | | |
| T7.6 | Cash flow | Agent + human review | T7.3 | Todo | | |
| T7.7 | AR/AP aging and statements | Agent | T7.3, T4.4, T5.2 | Todo | | |
| T7.8 | Sales, expenses and tax summaries | Agent | T7.3 | Todo | | |
| T7.9 | Department P&L and budgets | Agent | T7.5, T1.3 | Todo | | |
| T7.10 | Scheduled report emails | Agent | T7.3, T4.3 | Todo | | |

## Phase 8: Onboarding, hardening, launch (MVP)

| ID | Title | Type | Depends on | Status | PR | Notes |
|---|---|---|---|---|---|---|
| T8.1 | Onboarding wizard and sample data | Agent | T1.3, T2.1, T2.9, T1.4 | Todo | | |
| T8.2 | E2E critical flows | Agent | T4.4, T5.3, T6.4, T7.5 | Todo | | |
| T8.3 | Ledger integrity checks | Agent + human review | T7.7 | Todo | | |
| T8.4 | Security hardening | Agent + human review | T1.4, T8.2 | Todo | | |
| T8.5 | Performance | Agent | T7.5 | Todo | | |
| T8.6 | Observability and deployment | Agent | T0.4 | Todo | | |
| T8.7 | UX acceptance pass | Agent + human | T8.1, T8.2 | Todo | | |

## Phase 9: Post-MVP extensions

| ID | Title | Type | Depends on | Status | PR | Notes |
|---|---|---|---|---|---|---|
| T9.1 | Country tax pack | Agent + human review | T2.5, T7.8 | Todo | | |
| T9.2 | E-invoicing integration | Agent + human review | T4.3, T9.1 | Todo | | |
| T9.3 | Customer portal and online payments | Agent | T4.4 | Todo | | |
| T9.4 | Public API, API keys and webhooks | Agent + human review | T8.4 | Todo | | |
| T9.5 | Approval workflows | Agent | T5.1, T1.4 | Todo | | |
| T9.6 | Receipt and bill OCR with AI | Agent | T5.3 | Todo | | |
| T9.7 | Bank feeds | Agent | T6.2 | Todo | | |
| T9.8 | Inventory | Agent + human review | T4.1, T5.1 | Todo | | |
| T9.9 | Fixed assets and depreciation | Agent + human review | T2.3 | Todo | | |
| T9.10 | Cash-basis reporting | Agent + human review | T7.5 | Todo | | |

## Phase 10: Multi-entity split (v2)

| ID | Title | Type | Depends on | Status | PR | Notes |
|---|---|---|---|---|---|---|
| T10.1 | Entity switcher and scoped roles | Agent + human review | T8.4 | Todo | | |
| T10.2 | Per-entity chart of accounts overrides | Agent | T10.1 | Todo | | |
| T10.3 | Intercompany transactions | Agent + human review | T10.1, T2.3 | Todo | | |
| T10.4 | Unrealized FX revaluation | Agent + human review | T2.10 | Todo | | |
| T10.5 | Consolidation engine and reports | Agent + human review | T10.3, T10.4 | Todo | | |
| T10.6 | Split migration tool | Agent + human review | T10.1, T10.3 | Todo | | |
