# Phase 5 - Purchases

Goal: bills, expenses and payments out. Mirrors Phase 4 patterns. Posting rules: `docs/02` section 9.

### T5.1 - Bills (backend + UI)
- Type: Agent + human review
- Depends on: T2.3, T2.5, T2.8, T3.1, T3.2, T1.7
- Parallel-safe: yes
- Goal: Record what you owe.
- Deliverables: `Bill`, `BillLine`, states, posting, edit/void via reverse-and-repost, attachments, due dates, form UI (<= 7 visible fields), list page.
- Acceptance: Posting tests (domestic, foreign currency, recoverable input tax); edit safety same as invoices; permissions and audit covered.
- Review: Human + accountant.

### T5.2 - Payments made and vendor credits
- Type: Agent + human review
- Depends on: T5.1, T2.10
- Parallel-safe: yes
- Goal: Pay bills and handle credits.
- Deliverables: `PaymentMade` with allocation, vendor advances, `VendorCredit`, realized FX, UI "Pay bill" in <= 2 clicks, void.
- Acceptance: Ledger per posting table; cannot over-allocate; cross-brand bank account uses inter-brand clearing correctly.
- Review: Human.

### T5.3 - Quick expense
- Type: Agent
- Depends on: T2.3, T2.1, T1.3, T0.6
- Parallel-safe: yes
- Goal: The 15-second expense.
- Deliverables: `Expense` with amount/currency/date/vendor/category/brand/paid-through/receipt; mobile camera upload; Save & add another; recent-categories defaults; provider-agnostic OCR hook interface (no implementation yet).
- Acceptance: Playwright flow <= 15 s; works on a phone viewport; receipts stored and viewable; ledger entries correct incl. foreign currency.

### T5.4 - Purchase orders
- Type: Agent
- Depends on: T5.1, T4.3
- Parallel-safe: yes
- Goal: PO -> bill.
- Deliverables: `PurchaseOrder` states, PDF/email, convert to bill (partial allowed), UI.
- Acceptance: No ledger impact until billed; conversion links documents; tests.

### T5.5 - Recurring bills and expenses
- Type: Agent
- Depends on: T5.1, T5.3, T4.7
- Parallel-safe: yes
- Goal: Automate repeat costs.
- Deliverables: Recurring profiles for bills and expenses reusing the Phase 4 scheduler.
- Acceptance: Idempotent generation under repeated job runs; pause/resume.
