# Phase 10 - Multi-entity split (v2)

Trigger: when a brand becomes a separate legal entity. Needs its own spec (`docs/specs/split.md`) reviewed by the accountant. Design hooks already exist (`docs/02` section 14).

### T10.1 - Entity switcher and scoped roles
- Type: Agent + human review
- Depends on: T8.4
- Goal: Users belong to one or more entities with per-entity roles; UI switcher; every selector honors the active entity.
- Acceptance: A user without access to an entity can't read or infer its data; permission matrix extended.

### T10.2 - Per-entity chart of accounts overrides
- Type: Agent
- Depends on: T10.1
- Goal: Entities can customize accounts while sharing a group template.

### T10.3 - Intercompany transactions
- Type: Agent + human review
- Depends on: T10.1, T2.3
- Goal: Mirrored postings between entities, with intercompany accounts replacing inter-brand clearing for cross-entity flows.
- Acceptance: Each side balances in its own books; intercompany balances agree and are reconcilable.

### T10.4 - Unrealized FX revaluation
- Type: Agent + human review
- Depends on: T2.10
- Goal: Period-end revaluation job for open foreign-currency AR/AP and bank balances, with auto-reversal next period.
- Acceptance: Revalued balances tie to closing rates; journals reversible; reports footnote removed.

### T10.5 - Consolidation engine and reports
- Type: Agent + human review
- Depends on: T10.3, T10.4
- Goal: Translate each entity to group reporting currency (balance sheet at closing rate, P&L at average/transaction rate, difference to translation reserve), eliminate intercompany, produce consolidated P&L/BS/CF.
- Acceptance: Consolidated balance sheet balances; eliminations net to zero; golden tests with a 3-entity scenario.

### T10.6 - Split migration tool
- Type: Agent + human review
- Depends on: T10.1, T10.3
- Goal: Move a brand into a new entity at a period-end cutoff per `docs/02` section 14.
- Deliverables: Dry-run report, real run, opening balances in the new entity, matching transfer entries in the old entity, open invoices/bills migrated as opening documents, bank accounts/sequences/contact balances moved, full audit trail.
- Acceptance: After the run, both entities' trial balances balance; combined balances equal pre-split totals; the dry-run predicts the run exactly; rollback plan documented.
