# Phase 6 - Banking

Goal: see cash, import statements, categorize quickly, reconcile.

### T6.1 - Bank, cash and card accounts
- Type: Agent
- Depends on: T2.1, T1.3, T2.3
- Parallel-safe: yes
- Goal: Money accounts per brand and currency.
- Deliverables: `BankAccount` (1:1 with a ledger account, brand, currency, opening balance), transfers between accounts (same and cross-currency with FX), Banking overview page with balances.
- Acceptance: Transfer posts per `docs/02` section 9; cross-brand transfers produce inter-brand clearing lines; balances equal ledger.

### T6.2 - Statement import
- Type: Agent
- Depends on: T6.1, T3.3
- Parallel-safe: yes
- Goal: Get bank lines in.
- Deliverables: CSV (mapping wizard, saved mappings) and OFX import; dedupe via row hash; `BankTransaction` statuses (uncategorized, matched, categorized, excluded); list UI.
- Acceptance: Re-importing the same file adds nothing; bad rows reported; large files handled in background.

### T6.3 - Categorize and match
- Type: Agent
- Depends on: T6.2, T4.4, T5.2, T5.3
- Parallel-safe: yes
- Goal: Turn bank lines into entries in two clicks.
- Deliverables: Match suggestions to existing invoices/payments/bills/expenses (amount, date, reference), create expense or deposit directly from a bank line, rules engine (text contains -> category/vendor/brand), provider-agnostic AI suggestion interface (off by default).
- Acceptance: Accepting a match never double-posts; rules are previewable; every created entry follows normal posting services.

### T6.4 - Reconciliation
- Type: Agent + human review
- Depends on: T6.3
- Parallel-safe: no
- Goal: Prove bank = books.
- Deliverables: Reconcile screen (statement date/balance, tick items, live difference), finish only at zero difference, reconciled items locked from edit, undo (Accountant), reconciliation report.
- Acceptance: Cannot finish with a difference; editing a reconciled transaction is blocked with guidance; tests incl. multi-currency accounts.
- Review: Human + accountant.
