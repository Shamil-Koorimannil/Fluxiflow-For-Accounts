# Phase 3 - Contacts and items

Goal: the master data that documents depend on, plus the reusable list and search patterns.

### T3.1 - Customers and vendors
- Type: Agent
- Depends on: T1.3, T2.1
- Parallel-safe: yes
- Goal: Manage contacts, usable inline in forms.
- Deliverables: `Contact` (customer/vendor flags, addresses, default currency, payment terms, tax id), list + detail + edit UI, reusable **inline quick-create drawer**, duplicate warning, balances per entity (computed via selectors).
- Acceptance: Creating a customer from inside an invoice form needs no page navigation; duplicate email/name warning; permissions tested.

### T3.2 - Items and services
- Type: Agent
- Depends on: T2.1, T2.5
- Parallel-safe: yes
- Goal: Catalog for quick line entry.
- Deliverables: `Item` (kind, unit, sale/purchase rate, income/expense account via category, tax), list/detail/edit UI, typeahead component for forms.
- Acceptance: No stock tracking; selecting an item autofills description, rate, tax; inline create supported.

### T3.3 - CSV import/export framework
- Type: Agent
- Depends on: T3.1, T3.2
- Parallel-safe: yes
- Goal: Move data in and out easily, including from Zoho Books.
- Deliverables: Upload -> column mapping -> validation preview -> dry run -> import with error report; background job for large files; export of any list; **Zoho Books export mappers** (contacts, items, invoices, bills) with documented column mapping.
- Acceptance: Bad rows reported with line numbers and reasons; import is idempotent per row key; no partial imports on failure of an atomic batch (configurable).

### T3.4 - Standard list-page pattern
- Type: Agent
- Depends on: T0.6, T0.8
- Parallel-safe: yes
- Goal: One list experience reused everywhere.
- Deliverables: DataTable composition with search, filters, sort, saved views, bulk actions, cursor pagination, column chooser, empty state; applied to contacts and items; documented pattern for documents.
- Acceptance: Handles 100k rows with server-side pagination; keyboard accessible; URL-synced filters.

### T3.5 - Command palette and global search
- Type: Agent
- Depends on: T3.1, T0.8
- Parallel-safe: yes
- Goal: Ctrl+K to jump anywhere.
- Deliverables: `/api/v1/search` (contacts, documents by number, reports, actions), palette UI, recent items.
- Acceptance: Results in < 300 ms on seed data; respects permissions and entity scoping.
