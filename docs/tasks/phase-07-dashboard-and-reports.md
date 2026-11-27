# Phase 7 - Dashboard and reports

Goal: answers in seconds, downloadable. All reports read the ledger via one query layer. Specs: `docs/02` section 17, `docs/03` sections 3, 5.4, 6.

### T7.1 - Report query layer
- Type: Agent + human review
- Depends on: T2.3, T1.8
- Parallel-safe: no
- Goal: One correct, fast way to query the ledger.
- Deliverables: `reports.selectors` taking `ReportFilter` (entity, brand, department, period, display currency); account-tree rollups; grouping by brand/department/month; comparison periods; **drill-down contract** (each number carries filter params for the transaction list); display-currency conversion with "approximate" flag.
- Acceptance: Golden tests on the seed scenario; every total ties to the ledger; drill-down list sums equal the clicked number.
- Review: Human + accountant.

### T7.2 - Dashboard
- Type: Agent
- Depends on: T7.1, T4.1, T5.1, T0.8
- Parallel-safe: yes
- Goal: Five questions at a glance.
- Deliverables: Dashboard API (widgets cached ~60 s) and UI per `docs/03` section 3 and the approved prototype: cash, receivables, payables, income vs expense, needs attention, recent activity; empty state; skeletons; mobile layout.
- Acceptance: Loads < 2 s on seed data; respects the global filters; numbers tie to reports.

### T7.3 - Report hub and export framework
- Type: Agent
- Depends on: T7.1, T0.6
- Parallel-safe: yes
- Goal: One report layout, one download experience.
- Deliverables: Report hub (plain-English cards), shared report page component (filters, table, totals, drill-down links, compare toggle), exporters for **PDF (WeasyPrint with brand letterhead), Excel (openpyxl), CSV** from one data structure.
- Acceptance: Any report reachable in <= 3 clicks from Home; exports match on-screen numbers exactly; large reports stream.

### T7.4 - Trial balance and general ledger
- Type: Agent
- Depends on: T7.3
- Parallel-safe: yes
- Goal: Accountant essentials.
- Deliverables: Trial balance (movement and closing views) and general ledger with running balance; Accountant mode only; drill to journal.
- Acceptance: Trial balance totals net to zero; GL running balance equals trial balance.

### T7.5 - Profit & Loss and Balance Sheet
- Type: Agent + human review
- Depends on: T7.3
- Parallel-safe: yes
- Goal: The two core statements, by brand and department.
- Deliverables: Accrual P&L (group by none/brand/department/month, compare previous period) and Balance Sheet (as-of date, current-year earnings line).
- Acceptance: Assets = Liabilities + Equity overall **and per brand**; P&L by brand sums to the total; golden tests.
- Review: Human + accountant.

### T7.6 - Cash flow
- Type: Agent + human review
- Depends on: T7.3
- Parallel-safe: yes
- Goal: Where cash went.
- Deliverables: Indirect-method cash flow from ledger movements.
- Acceptance: Net change equals change in cash/bank account balances for the period.
- Review: Human + accountant.

### T7.7 - AR/AP aging and statements
- Type: Agent
- Depends on: T7.3, T4.4, T5.2
- Parallel-safe: yes
- Goal: Who owes whom.
- Deliverables: Aging buckets (current, 1-30, 31-60, 61-90, 90+) in document and functional currency; customer/vendor statements (PDF + email).
- Acceptance: Sum of open balances equals AR/AP account balance; statements list invoices, credits and payments correctly.

### T7.8 - Sales, expenses and tax summaries
- Type: Agent
- Depends on: T7.3
- Parallel-safe: yes
- Goal: Simple summaries.
- Deliverables: Sales (by customer/item), Expenses (by category/vendor), Tax summary (collected vs paid per rate).
- Acceptance: Totals tie to P&L and tax accounts; filters and drill-down work.

### T7.9 - Department P&L and budgets
- Type: Agent
- Depends on: T7.5, T1.3
- Parallel-safe: yes
- Goal: Departmental accountability.
- Deliverables: Minimal `Budget` model (fiscal year, category/account, brand/department, monthly amounts), CSV budget import, Budget vs Actual report, department view of P&L.
- Acceptance: Budget vs actual variance correct; department view sums to total P&L.

### T7.10 - Scheduled report emails
- Type: Agent
- Depends on: T7.3, T4.3
- Parallel-safe: yes
- Goal: Reports arrive without asking.
- Deliverables: Schedule (weekly/monthly) with recipients, brand/department filters and format (PDF/Excel); Celery beat; management UI.
- Acceptance: Runs once per schedule even if the job repeats; respects recipient permissions.
