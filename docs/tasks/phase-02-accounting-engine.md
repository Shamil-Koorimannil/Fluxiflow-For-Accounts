# Phase 2 - Accounting engine

Goal: a correct, immutable, multi-currency, per-brand ledger. **Highest-risk phase: human + accountant review required on every task marked so.** Do not start before T0.2 sign-off.

### T2.1 - Chart of accounts and categories
- Type: Agent + human review
- Depends on: T1.2, T0.2
- Parallel-safe: no
- Goal: Accounts, system mappings and user-facing categories.
- Deliverables: `Account`, `AccountMapping` (all keys from `docs/02` section 9), default CoA template (from T0.2), `Category` model mapping to accounts, Accountant-mode CoA screen, Settings > Categories screen in plain language.
- Acceptance: Cannot delete an account used in the ledger (deactivate only); cannot change type after use; mapping keys validated at entity creation.

### T2.2 - Ledger schema
- Type: Agent + human review
- Depends on: T2.1, T1.3, T1.6
- Parallel-safe: no
- Goal: Journal and JournalLine with DB-level safety.
- Deliverables: Models and migrations per `docs/02` section 5; CHECK constraints (amounts > 0, side in D/C); deferred constraint trigger for functional and reporting balance; immutability trigger (no UPDATE/DELETE except setting `reversed_by`); indexes from `docs/04` section 10; restricted DB role for the app.
- Acceptance: Direct SQL attempts to insert an unbalanced journal or modify a posted line fail; migration reversible.
- Review: Human (DB + accounting).

### T2.3 - Posting service
- Type: Agent + human review
- Depends on: T2.2, T2.4, T2.6, T1.5, T1.7
- Parallel-safe: no
- Goal: The only way to write the ledger.
- Deliverables: `post_journal(entity, date, lines, source, idempotency_key, user)` and `reverse_journal(journal, user, reason)`; validations from `docs/02` section 5; three-amount conversion; rounding line logic; **automatic per-brand inter-brand clearing lines**; idempotency; audit events.
- Acceptance: Hypothesis tests: random valid journals always persist balanced (functional, reporting, per brand); unbalanced/invalid always rejected; reversal nets every account/brand to zero; duplicate idempotency key returns the same journal; locked period rejected; concurrency test for double-post.
- Review: Human + accountant; second agent review.

### T2.4 - Fiscal years, periods and locking
- Type: Agent
- Depends on: T1.2
- Parallel-safe: yes
- Goal: Close months safely.
- Deliverables: `FiscalYear`, `Period`, entity `lock_date`, `assert_period_open(entity, date)`, override permission with audited reason, Settings (Accountant mode) UI.
- Acceptance: Posting on/before lock date fails with code `period_locked`; moving lock date backwards needs Admin/Accountant and is audited.

### T2.5 - Taxes and tax engine
- Type: Agent + human review
- Depends on: T2.1
- Parallel-safe: yes
- Goal: Correct tax math, inclusive and exclusive.
- Deliverables: `TaxRate`, `TaxGroup`, calculation service (per-line rounding, inclusive/exclusive, compound), account mappings, Settings UI, table-driven tests.
- Acceptance: Test table covers inclusive/exclusive, multiple taxes per line, zero-rated/exempt, rounding edge cases. Market defaults per open question Q1.

### T2.6 - Currencies and exchange rates
- Type: Agent + human review
- Depends on: T1.6, T1.2
- Parallel-safe: yes
- Goal: Rates and the three-amount conversion.
- Deliverables: `ExchangeRate`, `get_rate()` with fallback rules (`docs/02` section 7), inverse derivation, manual entry + CSV import UI, provider-agnostic feed interface (job stub), `convert()` returning txn/functional/reporting amounts, entity functional currency and group reporting currency settings.
- Acceptance: Missing rate raises `MissingExchangeRate` with a UI prompt; fallback age configurable; tests for direct, inverse and stale rates.

### T2.7 - Manual journals (Accountant mode)
- Type: Agent
- Depends on: T2.3, T1.9
- Parallel-safe: yes
- Goal: Accountants can post adjustments.
- Deliverables: `ManualJournal` (draft/posted/void), multi-line grid UI with live balance indicator, multi-currency lines, brand required per line, post/void via services.
- Acceptance: Cannot post unbalanced; void reverses; audit events written; uses the posting service only.

### T2.8 - Reverse-and-repost framework
- Type: Agent + human review
- Depends on: T2.3
- Parallel-safe: no
- Goal: A reusable, safe edit/void mechanism for all documents.
- Deliverables: Generic service per `docs/02` section 10: `repost(document, new_data)`, `void(document)`, `DocumentRevision` snapshots, optimistic concurrency (`version`, 409), hook points for per-document validation (e.g. allocation checks), tested with a dummy document type.
- Acceptance: Property test: reposting leaves the same net ledger effect as posting the new version once; locked-period edits refused with helpful error; concurrent edits produce one winner and one 409.
- Review: Human.

### T2.9 - Opening balances
- Type: Agent
- Depends on: T2.3, T2.1
- Parallel-safe: yes
- Goal: Start from existing books.
- Deliverables: Opening-balance service and UI (as-of date, accounts, bank balances, open invoices/bills as opening documents), CSV import, balancing to `opening_balance_equity`.
- Acceptance: Trial balance after import equals the file's totals; AR/AP open items tie to control accounts.

### T2.10 - Realized FX gain/loss
- Type: Agent + human review
- Depends on: T2.3, T2.6
- Parallel-safe: yes
- Goal: Correct settlement of foreign-currency documents.
- Deliverables: Service computing realized difference per allocation per `docs/02` section 7; used by payment tasks; tests.
- Acceptance: Zero difference at original rate; correct gain and loss at higher/lower rates; partial payments and multi-invoice allocations tested.

### T2.11 - Reclassify tool
- Type: Agent
- Depends on: T2.8
- Parallel-safe: yes
- Goal: Fix a wrong category, brand or department without editing history.
- Deliverables: Reclassify action on posted transactions (document-backed via repost; otherwise adjusting journal), UI in transaction detail, audit.
- Acceptance: Reports reflect the change in the correct period; locked periods blocked with guidance.
