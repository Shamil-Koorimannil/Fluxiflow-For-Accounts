# 02 - Domain Model and Accounting Rules

**This document is the accounting authority.** Status: Draft v0.1. It must be reviewed by an accountant (task T0.2) before ledger work (Phase 2) starts.

## 1. Principles
1. Double-entry ledger is the single source of truth for all money reports.
2. The ledger is append-only. History is never rewritten.
3. Users edit *documents*; the system keeps the ledger consistent by reversal + repost.
4. Everything is scoped to an **entity** and tagged with a **brand** (and optionally a **department**).
5. Amounts are stored in three currencies at posting time and never recomputed from today's rates.
6. Simple UI vocabulary is mapped to accounting concepts by the system (users pick "Category", the system posts to an Account).

## 2. Hierarchy
```
Group (tenant, reporting currency)
 `- Entity (set of books, functional currency)        v1: exactly one
      |- Brand       (dimension, required on every ledger line)
      `- Department  (dimension, optional on ledger lines)
```
- **Entity** owns: chart of accounts, periods, number sequences, tax settings, bank accounts, documents, ledger.
- **Brand** carries: name, code, default currency, letterhead (logo, address, tax registration no.), default bank details, invoice prefix, `future_entity_id` (nullable, set when split happens).
- **Department**: code, name, optional parent. Not a separate set of books.
- **Contacts** (customers/vendors) belong to the Group; balances are per entity.
- v1 stores `brand_id` and `department_id` as explicit indexed columns (fast filtering). A new dimension later (e.g. Project) is a migration plus a `Dimensions` dataclass change (ADR-004).

## 3. Core entities
| Entity | Key fields | Notes |
|---|---|---|
| Group | name, reporting_currency | |
| Entity | group, name, functional_currency, country, timezone, fiscal_year_start_month, department_required, lock_date | v1 one row |
| Brand / Department | see section 2 | |
| User, Membership | user, group, role (owner, admin, accountant, staff, viewer), scope (reserved) | |
| Currency | code, name, symbol, decimal_places | ISO 4217 seed |
| ExchangeRate | group, from_ccy, to_ccy, date, rate, source (manual/feed) | rate = units of `to` per 1 `from` |
| Account | entity, code, name, type, subtype, parent, currency (null = any), is_system, is_active | type: asset, liability, equity, income, expense |
| AccountMapping | entity, key, account | keys in section 9 |
| Category | entity, name, kind (income/expense), account | User-facing label over an account |
| TaxRate / TaxGroup | name, rate %, kind (sales/purchase/both), payable_account, receivable_account, is_compound | |
| Contact | group, name, is_customer, is_vendor, email, phone, addresses, default_currency, payment_terms_days, tax_id | |
| Item | name, kind (goods/service), unit, sale_rate, purchase_rate, income_account, expense_account, tax | no stock tracking in v1 |
| Journal | entity, date, memo, source_type, source_id, reversal_of, reversed_by, posting_key, created_by | immutable |
| JournalLine | journal, line_no, account, side (D/C), txn_currency, txn_amount, fx_rate, functional_amount, reporting_rate, reporting_amount, brand, department, contact, tax_rate, memo | immutable |
| Invoice, InvoiceLine | entity, brand, contact, number, status, issue_date, due_date, currency, fx_rate, tax_inclusive, totals, balance, current_journal, version | see section 8 |
| PaymentReceived, PaymentAllocation | deposit_account, amount, currency, fx_rate, allocations -> invoice/credit note | |
| CreditNote, Quote | like Invoice | |
| Bill, BillLine, PaymentMade, VendorCredit, PurchaseOrder | mirror of sales side | |
| Expense | brand, date, vendor?, category, amount, currency, paid_through_account, receipt | |
| ManualJournal | draft/posted/void, lines | Accountant mode |
| BankAccount | entity, brand, account (1:1), currency | |
| BankTransaction | bank_account, date, description, amount, hash, status, matched_to | imported rows |
| Reconciliation | bank_account, statement_date, statement_balance, status | |
| RecurringProfile | template doc, frequency, next_run, end, auto_send | |
| Attachment | generic target, file, uploaded_by | |
| DocumentRevision | document, version, snapshot (JSON), changed_by, reason | |
| NumberSequence | entity, doc_type, brand?, pattern, next_value, fiscal_year? | |
| FiscalYear, Period | entity, start, end, status | |
| Budget | entity, fiscal_year, account/category, brand?, department?, monthly amounts | minimal |
| AuditEvent | entity, actor, action, object_type, object_id, before, after, at, ip | append-only |

## 4. ER sketch
```mermaid
erDiagram
  GROUP ||--o{ ENTITY : has
  ENTITY ||--o{ BRAND : has
  ENTITY ||--o{ DEPARTMENT : has
  ENTITY ||--o{ ACCOUNT : has
  ENTITY ||--o{ JOURNAL : has
  JOURNAL ||--|{ JOURNAL_LINE : contains
  JOURNAL_LINE }o--|| ACCOUNT : posts_to
  JOURNAL_LINE }o--|| BRAND : tagged
  JOURNAL_LINE }o--o| DEPARTMENT : tagged
  CONTACT ||--o{ INVOICE : billed_to
  INVOICE ||--|{ INVOICE_LINE : has
  INVOICE }o--o| JOURNAL : current_posting
  PAYMENT_RECEIVED ||--|{ PAYMENT_ALLOCATION : allocates
  PAYMENT_ALLOCATION }o--|| INVOICE : to
  CONTACT ||--o{ BILL : billed_by
  BILL ||--|{ BILL_LINE : has
  BANK_ACCOUNT ||--o{ BANK_TRANSACTION : imports
  BANK_ACCOUNT ||--|| ACCOUNT : backed_by
```

## 5. Ledger design
**Journal**: header, immutable once created. A journal is never deleted. It can be *reversed* (a new journal with `reversal_of` pointing at it, and the original gets `reversed_by`).

**JournalLine** stores each line three ways:

| Column | Meaning |
|---|---|
| `side` | `D` or `C` (amounts are always positive) |
| `txn_currency`, `txn_amount` | What the document says (e.g. USD 500.00) |
| `fx_rate` | Transaction -> functional rate used |
| `functional_amount` | In the entity's currency (e.g. INR 41,500.00) |
| `reporting_rate`, `reporting_amount` | Functional -> group reporting currency (v1: usually 1.0) |

**Invariants (enforced in the posting service AND by DB constraints/triggers):**
1. For each journal, sum of debit `functional_amount` = sum of credit `functional_amount`.
2. Same for `reporting_amount`.
3. **Same, per brand.** If a journal's lines for one brand don't balance, the posting service adds **inter-brand clearing** lines (account mapping `interbrand_clearing`), one per affected brand, so each brand's books balance on their own. Example: Brand A's invoice is paid into Brand B's bank account -> Dr Bank (B), Cr Inter-brand (B), Dr Inter-brand (A), Cr AR (A). Net inter-brand balance across brands is always zero. This is also what makes the later entity split clean.
4. Amounts > 0; `side` in (D, C); account belongs to the same entity and is active and not a header-only account; brand belongs to the entity; department (if present) belongs to the entity.
5. Journal date is in an open period (section 11).
6. Posted rows can't be UPDATEd or DELETEd (DB trigger). The only permitted change is setting `reversed_by` on a journal.

## 6. Money and rounding
- `Decimal` everywhere, `ROUND_HALF_UP`, to `Currency.decimal_places` (JPY 0, USD 2, KWD 3).
- Document line amount = round(qty x rate - discount) in document currency.
- Tax is computed **per line**, rounded per line; document tax = sum of line taxes (default policy, entity-configurable later).
- Functional amount per journal line = round(txn_amount x fx_rate) to functional decimals. Because lines convert independently, small differences can appear. The posting service computes the difference and, if `|diff| <= 0.5 x minor_unit x line_count`, books it to the `rounding` account; otherwise it raises `LedgerImbalanceError`.
- The same procedure applies to reporting amounts.

## 7. Currency and FX
- Rate convention: `rate` = units of functional currency per 1 unit of foreign currency.
- Lookup `get_rate(from, to, date)`: exact date -> latest earlier date within `max_rate_age_days` (default 7) -> else error `MissingExchangeRate` (UI prompts the user to enter a rate). Inverse rates are derived from the opposite pair.
- A document may carry a **manual rate override** (stored on the document, `fx_rate_source = manual`).
- **Realized gain/loss**: when a foreign-currency document is settled, compute `allocated_txn x settlement_rate - allocated_txn x document_rate` (functional). Post the difference to `fx_gain_loss`. Partial payments always use the original document rate for the settled portion.
- **Unrealized revaluation** (open AR/AP and foreign-currency bank balances at period end) is a v2 task (T10.4). Until then, foreign-currency balances are shown at historical rates plus a report footnote.
- Foreign-currency bank accounts: ledger lines carry that currency as `txn_currency`.
- **Display currency** (global filter): converts report totals using the period-end rate, flagged as an approximate view. The ledger values stay the source.

## 8. Documents and state machines
Common: `draft` -> issued (posted) -> `void`. Numbers are assigned **on issue**. `overdue` is **derived** (`due_date < today and balance > 0`), never stored.

| Document | States | Payment-related derived states |
|---|---|---|
| Invoice | draft, sent (approved), partially_paid, paid, void | partially_paid/paid from allocations |
| Quote | draft, sent, accepted, declined, expired, converted | |
| Credit note | draft, open, applied (closed), void | |
| Bill | draft, open, partially_paid, paid, void | |
| Vendor credit | draft, open, applied, void | |
| Payment received / made | recorded, void | unapplied amount -> advance |
| Expense | recorded, void | |
| Manual journal | draft, posted, void | |
| Purchase order | draft, issued, billed, closed, void | |

Rules:
- Draft documents have **no ledger impact**, and can be edited or deleted freely.
- Issued documents have exactly one **current journal**. Void reverses it.
- A document cannot be deleted once issued. Void it.
- Payments cannot over-allocate. Excess becomes customer/vendor **advance** (a liability/asset account via mapping).

## 9. Posting rules (default)
`txn` = document currency amount; every line is also converted to functional and reporting amounts. Dimensions: brand from the document; department from the line (fallback to document); contact on AR/AP lines.

System account mapping keys: `accounts_receivable`, `accounts_payable`, `fx_gain_loss`, `rounding`, `opening_balance_equity`, `customer_advances`, `vendor_advances`, `undeposited_funds`, `interbrand_clearing`, `retained_earnings`, `unrealized_fx` (v2).

| Event | Debit | Credit |
|---|---|---|
| Invoice issued | AR (total) | Income account per line (net of discount); Tax payable per tax; Rounding if needed |
| Payment received (applied) | Bank / Undeposited funds (amount) ; FX loss if any | AR (allocated, at invoice rate); FX gain if any; Customer advances (excess) |
| Credit note issued | Income per line; Tax payable | AR |
| Credit note refunded | AR | Bank |
| Bill issued | Expense account per line (net); Input tax receivable | AP (total) |
| Payment made | AP (allocated at bill rate); Vendor advances (excess) ; FX loss if any | Bank (amount); FX gain if any |
| Vendor credit | AP | Expense per line; Input tax |
| Expense | Expense (net); Input tax | Paid-through account (bank/cash/card/reimbursable liability) |
| Bank transfer | To-account | From-account (cross-currency: both legs at their own currency, difference to `fx_gain_loss`) |
| Opening balances | per account entered | per account entered; balancing line to `opening_balance_equity` |
| Manual journal | as entered | as entered |
| Void / edit | exact reversal of current journal (same date) | |

Tax-inclusive documents: line tax = line_total x rate / (100 + rate); net = line_total - tax. Exclusive: tax = round(net x rate / 100).

## 10. Editing posted documents (reverse-and-repost)
User clicks **Edit** on an issued document. In one `transaction.atomic`:
1. `select_for_update` the document; check `version` (optimistic concurrency, else 409).
2. Validate: original journal date and new journal date both in open periods; for invoices/bills, new total >= amount already allocated; contact/currency change blocked if payments exist.
3. Save a `DocumentRevision` snapshot of the old state.
4. Post the **reversal** of the current journal (original date), then post the **new journal** from the updated document (document date).
5. Update `current_journal`, increment `version`, recompute balances and derived status.
6. Write an audit event with before/after.

Void = steps 1-3, reversal only, status `void`. Reports net out automatically; history shows both entries linked.
If a period is locked: direct edit is refused. The user corrects in the current period (credit note, adjusting journal) or an admin temporarily moves the lock date (audited).

## 11. Periods and locking
- `FiscalYear` (from `fiscal_year_start_month`) contains monthly `Period`s.
- Entity has a `lock_date`: no posting with `date <= lock_date`. Users with `ledger.override_lock` may post but every such action is audited with a reason.
- Moving the lock date backwards requires Admin/Accountant role and is audited.

## 12. Number sequences
- `NumberSequence(entity, doc_type, brand?, fiscal_year?)` with a pattern like `INV-{BRAND}-{YYYY}-{seq:05d}`.
- `next_number()` runs under `select_for_update`; numbers are assigned on issue, so deleting drafts never leaves gaps. Voided documents keep their numbers.
- Pattern, reset policy (yearly/never) and prefix are settings. Defaults pending Q4 in open questions.

## 13. Taxes
- Tax rates have an account for payable (sales) and receivable/recoverable (purchase).
- Tax groups combine rates (compound optional).
- Document-level `tax_inclusive` flag. Per-line tax rate. Tax totals per rate shown on documents and in the tax summary report.
- Country-specific returns (GST, VAT) are a post-MVP pack built on this data (T9.1).

## 14. Split-readiness (brand -> entity)
Design rules that make the future split a data migration, not a rewrite:
1. `entity_id` everywhere; sequences per (entity, doc type); bank accounts, tax registration and letterhead already belong to the brand.
2. Brand is required on every ledger line, and journals balance per brand, so a brand's full trial balance, P&L and balance sheet can be produced today from dimension filters alone.
3. Inter-brand clearing lines already isolate cross-brand cash movements; after the split they become intercompany balances.
4. Never hard-code the functional currency; read it from the entity.
Split procedure (T10.6): choose a cutoff date at a period end -> create the new entity (functional currency, sequences, accounts, taxes) -> post opening balances in the new entity from the brand's closing balances -> post matching transfer entries in the old entity -> migrate open invoices/bills as opening documents -> move the brand's bank accounts, sequences, contacts' balances -> old history stays in the old entity tagged by brand -> inter-brand balances become intercompany. A dry-run report precedes the real run.

## 15. Permissions
| Role | Can |
|---|---|
| Owner/Admin | Everything, including settings, users, period lock |
| Accountant | All accounting incl. journals, CoA, reconciliation, period close |
| Staff | Create and edit documents, record payments/expenses; cannot void posted documents or change settings (confirm with Q7) |
| Viewer | Read-only dashboards, documents, reports |
- Default deny. Every endpoint declares required permission(s). `Membership.scope` is reserved for later brand/entity scoping.

## 16. Audit log
Append-only `AuditEvent` for every create/update/void/post/lock-change/permission-change/export with actor, before/after JSON, timestamp and IP. Visible in Accountant mode.

## 17. Reporting rules (v1: accrual)
| Report | Derivation |
|---|---|
| Trial balance | Sum of debit/credit by account for `date <= end` (and `>= start` for movement view) |
| General ledger | Journal lines per account, with running balance |
| Profit & Loss | Income minus expense accounts in the period; group by none / brand / department / month; compare to previous period |
| Balance sheet | Asset, liability, equity balances as of date; plus current-year earnings line; **must satisfy Assets = Liabilities + Equity** (also per brand) |
| Cash flow | Indirect method from ledger movements; must tie to cash/bank balance change |
| AR/AP aging | Open document balances by bucket (current, 1-30, 31-60, 61-90, 90+); sum must equal AR/AP account balance |
| Sales/expense/tax summaries | Grouped ledger lines by customer, item, category, tax rate |
| Department P&L / budget vs actual | P&L filtered by department; budgets compared to actuals |
- All reports accept `ReportFilter(entity, brand, department, from, to, display_currency)` and support **drill-down**: every number links to the filtered transaction list.
- Reconciliation checks run nightly (T8.3): trial balance = 0, AR/AP tie-out, no unbalanced journals, no sequence gaps.

## 18. Out of scope here
Inventory costing, payroll, fixed assets, consolidation and unrealized FX (v2): each gets its own spec before work starts.
