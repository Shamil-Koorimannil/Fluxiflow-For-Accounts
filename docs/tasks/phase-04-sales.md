# Phase 4 - Sales

Goal: quote -> invoice -> payment, in under a minute for the common case. Posting rules: `docs/02` section 9. UX: `docs/03` section 5.2.

### T4.1 - Invoice backend
- Type: Agent + human review
- Depends on: T2.3, T2.5, T2.8, T3.1, T3.2, T1.7
- Parallel-safe: no
- Goal: Invoices that post correctly and edit safely.
- Deliverables: `Invoice`, `InvoiceLine`; totals service (discount, tax inclusive/exclusive, rounding); states; number assigned on issue; posting through the ledger; balance tracking and derived overdue; edit/void via reverse-and-repost; API with OpenAPI; multi-currency with rate override.
- Acceptance: Posting-rule tests for domestic, foreign-currency, inclusive-tax and discounted invoices; edit changes ledger by reversal + repost; cannot reduce total below allocated payments; draft has no ledger rows; permissions and audit covered.
- Review: Human + accountant.

### T4.2 - Invoice form UI
- Type: Agent
- Depends on: T4.1, T0.6, T0.8, T3.1, T3.2
- Parallel-safe: no
- Goal: The 60-second invoice.
- Deliverables: New/edit invoice page per approved prototype: <= 7 visible fields, More options collapsed, inline customer create, keyboard line entry, live totals with base-currency equivalent, rate chip when currencies differ, autosave draft, preview panel, undo toast.
- Acceptance: Playwright flow creates a 2-line invoice in <= 12 interactions and < 60 s; mobile layout usable; all copy follows the glossary.

### T4.3 - Invoice PDF and email
- Type: Agent
- Depends on: T4.1, T0.4
- Parallel-safe: yes
- Goal: Professional, brand-correct output.
- Deliverables: WeasyPrint invoice template using the brand letterhead (logo, address, tax registration, bank details); email send via Celery with PDF attached; editable email text; sent log and resend; invoice detail page with status timeline.
- Acceptance: PDF matches the prototype; amounts correct in document currency; sends are logged and retry on failure.

### T4.4 - Payments received
- Type: Agent + human review
- Depends on: T4.1, T2.10
- Parallel-safe: yes
- Goal: Record money in, fast.
- Deliverables: `PaymentReceived`, `PaymentAllocation`; partial, multi-invoice, over-payment to customer advance; deposit to bank/undeposited funds; realized FX via T2.10; "Record payment" from an invoice in <= 2 clicks and standalone; void restores invoice balances.
- Acceptance: Property tests: allocations never exceed invoice balance; ledger entries match `docs/02` section 9 incl. FX and cross-brand deposit (inter-brand clearing); void leaves net zero.
- Review: Human + accountant.

### T4.5 - Quotes
- Type: Agent
- Depends on: T4.1, T4.3
- Parallel-safe: yes
- Goal: Estimate -> invoice.
- Deliverables: `Quote` (draft/sent/accepted/declined/expired/converted), PDF/email, convert to invoice copying lines and linking both.
- Acceptance: Converting is one click; expired state derived from date; no ledger impact for quotes.

### T4.6 - Credit notes and refunds
- Type: Agent + human review
- Depends on: T4.1, T4.4
- Parallel-safe: yes
- Goal: Correct customer overpayments and returns.
- Deliverables: `CreditNote` with posting, apply to invoices, refund payment, UI.
- Acceptance: Ledger matches posting table; applying reduces invoice balance; refunds create the right bank entries; tests incl. multi-currency.
- Review: Human.

### T4.7 - Recurring invoices and reminders
- Type: Agent
- Depends on: T4.1, T4.3
- Parallel-safe: yes
- Goal: Automate repeat billing and follow-ups.
- Deliverables: `RecurringProfile` (frequency, start/end, auto-send), Celery beat job that creates invoices idempotently, reminder schedule (before/after due date) with email templates, pause/resume UI.
- Acceptance: Tests with frozen time prove one invoice per period even if the job runs twice; reminders respect paid status.
