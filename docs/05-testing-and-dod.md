# 05 - Testing Strategy and Definition of Done

AI agents are only as safe as the tests around them. Tests are the contract.

## 1. Test layers
| Layer | Tools | What |
|---|---|---|
| Unit | pytest, Vitest | Pure logic: money, rounding, tax, FX, selectors, components |
| Integration | pytest-django + Postgres | Services, API endpoints, permissions, migrations |
| Property-based | Hypothesis | Ledger invariants, rounding, allocation math |
| Golden/report tests | pytest | Seed scenario -> exact expected report numbers |
| E2E | Playwright | Critical user flows, timed flow and click-count checks |
| Concurrency | pytest + threads | Sequences, simultaneous edits, double posting |

## 2. Ledger invariants (must always hold, tested with Hypothesis)
1. Every journal: sum(debit) = sum(credit) in functional currency, reporting currency, and **per brand**.
2. Trial balance of the whole ledger nets to zero at any date.
3. Reversal of a journal nets every account/brand/department to zero for that journal.
4. Posted rows are immutable (UPDATE/DELETE rejected).
5. Reverse-and-repost of a document leaves net effect equal to posting the new version once.
6. Open invoice balances sum to the AR account balance (same for AP).
7. Assets = Liabilities + Equity, overall and per brand.
8. Realized FX: settling at the original rate yields zero gain/loss; any other rate yields exactly the computed difference.
9. Document numbers have no gaps or duplicates, even under concurrent issue.
10. A locked period rejects postings (and edits that would touch it).

## 3. Seed scenario (shared fixtures)
`seed_demo` and test factories build "Acme Group": one entity (functional currency from config), 3 brands (two with foreign default currencies), 3 departments, a standard CoA, taxes, 20 customers/vendors, 12 months of invoices, bills, expenses, payments, 2 bank accounts. Golden report tests assert exact figures from this scenario.

## 4. Critical E2E flows (T8.2)
1. Sign up -> onboarding wizard -> dashboard.
2. Create customer inline -> invoice -> send -> record payment -> P&L and receivables reflect it.
3. Foreign-currency invoice paid at a different rate -> realized FX appears.
4. Quick expense with receipt -> shows in expenses report by brand/department.
5. Bill -> payment made -> payables update.
6. Bank CSV import -> categorize/match -> reconcile to zero difference.
7. Edit a posted invoice -> reports update; history shows reversal and repost.
8. Locked period blocks an edit with a helpful message.
9. Download P&L as PDF, Excel, CSV.
10. Role checks: Viewer cannot create; Staff cannot void.

## 5. CI gates (every PR)
ruff, eslint, prettier, mypy, tsc, pytest (with Postgres), Vitest, migration check (`makemigrations --check`), OpenAPI/client drift check, import-linter (module boundaries), frontend build, E2E smoke subset. Nightly: full E2E, integrity check, dependency audit.

## 6. Coverage
Ledger, tax, currency, core: >= 95% line and branch. Other backend apps: >= 85%. Frontend: critical components/hooks tested; flows covered by E2E.

## 7. Definition of Done (per task)
- [ ] All acceptance criteria in the task file met
- [ ] Unit + integration tests (and property/E2E where the task says)
- [ ] `make check` passes locally and in CI
- [ ] Migrations included, reviewed, reversible where possible, no edits to applied migrations
- [ ] OpenAPI regenerated and committed; generated client unchanged by hand
- [ ] Permissions enforced and tested (including entity scoping)
- [ ] Audit events written for state changes
- [ ] Docs updated if any rule/behavior changed
- [ ] UX targets verified for screens (field count, steps, timing, empty/loading/error states)
- [ ] Accessibility basics (keyboard, labels, focus)
- [ ] No secrets/PII; no skipped or weakened tests
- [ ] `STATUS.md` updated

## 8. Review protocol
1. Author agent opens the PR using the template.
2. A **different agent** (or model) reviews using the review prompt in `docs/tasks/README.md`.
3. Human review is **mandatory** for: ledger/posting changes, migrations on ledger tables, permission changes, tax/FX logic, anything touching money rounding. Ideally with the accountant for posting rules.
4. Merge only when CI is green and review comments are resolved.
