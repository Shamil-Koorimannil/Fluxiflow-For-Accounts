# Phase 9 - Post-MVP extensions (market-dependent)

Each task here **needs its own short spec doc** (`docs/specs/<name>.md`) approved before an agent starts.

### T9.1 - Country tax pack
- Type: Agent + human review
- Depends on: T2.5, T7.8
- Goal: Statutory tax returns for the chosen market (e.g. GST/VAT summaries and filing exports).
- Acceptance: Output matches an accountant-prepared sample for the seed data.

### T9.2 - E-invoicing integration
- Type: Agent + human review
- Depends on: T4.3, T9.1
- Goal: Comply with mandated e-invoice formats/portals if applicable.

### T9.3 - Customer portal and online payments
- Type: Agent
- Depends on: T4.4
- Goal: Customers view and pay invoices online (gateway per market). Payments post through the normal payment service.

### T9.4 - Public API, API keys and webhooks
- Type: Agent + human review
- Depends on: T8.4
- Goal: Documented external API (scoped keys, rate limits) and webhooks for key events.

### T9.5 - Approval workflows
- Type: Agent
- Depends on: T5.1, T1.4
- Goal: Threshold-based approval of bills/expenses (and optionally edits of posted documents, see Q7).

### T9.6 - Receipt and bill OCR with AI
- Type: Agent
- Depends on: T5.3
- Goal: Extract fields from receipts/bills into a pre-filled draft. Always human-confirmed; never auto-posts.

### T9.7 - Bank feeds
- Type: Agent
- Depends on: T6.2
- Goal: Automatic statement import via an aggregator suited to the market.

### T9.8 - Inventory
- Type: Agent + human review
- Depends on: T4.1, T5.1
- Goal: Stock tracking and COGS posting. Treat as a mini-project with its own domain spec (costing method, adjustments, valuation report).

### T9.9 - Fixed assets and depreciation
- Type: Agent + human review
- Depends on: T2.3
- Goal: Asset register and scheduled depreciation journals.

### T9.10 - Cash-basis reporting
- Type: Agent + human review
- Depends on: T7.5
- Goal: Cash-basis P&L alongside accrual (income/expense recognized on payment allocation).
