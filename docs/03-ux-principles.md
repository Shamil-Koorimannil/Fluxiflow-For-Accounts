# 03 - UX Principles and Screen Specs

Status: Draft v0.1. Prototypes for the four key screens (T0.7) must be approved before the real screens are built.

**Principle: simple on top, strict underneath.** Users never see debits, credits or journals unless they switch on Accountant mode.

## 1. Navigation: six menus only
| Menu | Contains |
|---|---|
| Home | Dashboard |
| Sales | Invoices, customers, payments received, quotes, credit notes, recurring |
| Purchases | Bills, expenses, vendors, payments made, purchase orders |
| Banking | Accounts, transactions, reconciliation |
| Reports | Report hub |
| Settings | Company, brands, departments, users, taxes, currencies, categories, import/export |

- Header (always): global search / command palette (Ctrl+K), **"+ New"** menu (Invoice, Bill, Expense, Payment), global filter bar, user menu.
- **Accountant mode** (role or toggle) adds: Chart of accounts, Manual journals, Audit log, Periods and locking, extra reports (trial balance, general ledger, journal report).
- No more top-level menus without an ADR.

## 2. Global filter bar
Brand (default "All brands") | Department | Period (this month, last month, this quarter, this FY, custom) | Display currency.
- Persisted per user and mirrored in URL params. Applies to dashboard, lists and reports.
- Amounts show in their original currency with the functional/display equivalent in lighter text beneath.

## 3. Dashboard
Answers five questions at a glance; max 6 widgets.
1. **Cash**: total cash and bank balance (click -> Banking).
2. **Money owed to you**: receivables total, overdue highlighted (click -> overdue invoices).
3. **Money you owe**: payables total, due this week highlighted.
4. **Income vs expense**: monthly bars for the last 12 months or the selected period, with profit line.
5. **Needs attention**: overdue invoices, bills due soon, unreconciled bank items.
6. **Recent activity**: last 10 documents/payments.
Empty state: a friendly "Create your first invoice" and "Import your data" actions. Load < 2 s, skeletons while loading.

## 4. Adding entries
- One "+ New" menu: Invoice, Bill, Expense, Payment. Same actions available from list page headers.
- **Single-page forms**, smart defaults: today's date, auto-number (assigned on issue), the user's default brand, brand's default currency, last-used tax and category.
- **<= 7 visible fields** on a primary form. Everything else under "More options" (collapsed): department, discount, shipping/adjustment, terms, reference no., attachments, custom message.
- Inline create (drawer) for customers, vendors and items without leaving the form.
- Keyboard-friendly line items (Tab/Enter adds a row), live totals, live PDF-style preview panel on wide screens.
- Autosave drafts. Inline validation as you type, never a wall of errors after submit.
- Undo toast after save, delete, void.
- Mistakes: always an **Edit** button on issued documents (system does reverse-and-repost). Blocked cases explain why in plain words and offer the right next step (e.g. "This month is closed. Create a credit note instead").

## 5. Four key screens (spec for prototypes and build)

### 5.1 Dashboard
Top: filter bar. Row 1: three stat cards (Cash, Receivables, Payables). Row 2 (left, 2/3): income vs expense chart with a "This month / This FY / Last 12 months" toggle; (right, 1/3): "Needs attention" list. Row 3: recent activity table. Mobile: stacked, same order.

### 5.2 New invoice
Fields: Customer (typeahead + inline create) | Invoice date | Due date (from payment terms) | Brand (default) | Currency (default from brand; shows rate chip if different from base) | Line items (item/description, qty, rate, tax, amount) | Notes. Totals box (subtotal, tax, total, in document currency and base-currency equivalent). **More options** collapsed. Actions: **Save & send** (primary), Save as draft, Cancel. Right panel: preview.

### 5.3 Quick expense
Amount (autofocus) + currency | Date | Vendor (optional typeahead) | Category | Brand | Paid through (default last used) | Receipt (camera/upload). Actions: Save, Save & add another. Mobile-first. Target <= 15 s.

### 5.4 Report page
Header: report name + one-line plain description. Filter row: period preset, brand, department, display currency, compare-to-previous toggle. Body: table with totals; **click any number to drill down** to transactions. Top-right: **Download** (PDF, Excel, CSV), Print, Schedule email. Same layout for every report.

## 6. Reports hub
Plain-English list (cards) of ~8 reports:
| Report | Description shown to users |
|---|---|
| Profit & Loss | "Am I making money?" |
| Balance Sheet | "What do I own and owe?" |
| Cash Flow | "Where did my cash go?" |
| Receivables | "Who owes me money?" |
| Payables | "Whom do I owe?" |
| Sales | "What am I selling, and to whom?" |
| Expenses | "Where am I spending?" |
| Tax Summary | "What tax do I collect and pay?" |
Accountant mode adds: Trial Balance, General Ledger, Journal Report, Budget vs Actual. "Department P&L" is P&L with "Group by: Department".

## 7. Copy glossary (user term -> system term)
| Users see | System concept |
|---|---|
| Category | Account (via Category mapping) |
| Money received / Money paid | Payment received / Payment made |
| Customer owes / You owe | Accounts receivable / payable |
| Paid through | Credit account of an expense |
| Void | Reverse the posting, keep the document |
| Brand, Department | Dimensions |
| Closed month | Locked period |
Rules: sentence case, short verbs ("Save & send"), no accounting jargon outside Accountant mode, errors say what to do next.

## 8. Multi-currency in the UI
- Show document currency prominently; show base-currency equivalent in muted text.
- Exchange rate appears as a small editable chip ("1 USD = 83.20 INR, 12 Nov") only when currencies differ.
- Missing rate -> inline prompt to enter it, never a dead end.

## 9. Other UX requirements
- Setup wizard <= 5 minutes (company, base currency, brands + their currencies, departments, categories template, optional opening balances, invite team).
- Command palette (Ctrl+K): jump to any document, contact, report or action. Keyboard shortcuts for New invoice/expense.
- Every list: search, filters, sort, saved views, bulk actions where useful, empty state with one action.
- Responsive: dashboard, quick expense, report viewing and invoice view must work on phones. Complex grids (journals, reconciliation) may be desktop-first.
- Accessibility: WCAG 2.1 AA, keyboard navigation, focus states, labelled fields, no color-only signals.
- Performance budgets: dashboard < 2 s, lists < 1 s, reports < 3 s on seed data; skeleton loaders everywhere.

## 10. Measurable targets (tested)
| Goal | Target |
|---|---|
| Create invoice | <= 60 s, <= 12 interactions for a 2-line invoice |
| Record expense | <= 15 s |
| Download any report | <= 3 clicks from Home |
| Fields visible on a primary form | <= 7 |
| Onboarding | <= 5 min |

## 11. Deliberately left out of v1
Sales orders, delivery challans, retainer invoices, time tracking, custom functions/workflows, template designer, inventory, multi-step approval chains.

## 12. Design system components (T0.6)
Button, IconButton, Input, MoneyInput (currency-aware decimals), Select/Combobox, DatePicker, DateRange, DataTable (sort/filter/saved views/pagination), Dialog/Drawer, Toast (with undo), EmptyState, Skeleton, FilterChip, PageHeader, StatCard, Badge (status), Tabs, Stepper, FileDrop, AmountDisplay (original + equivalent).
