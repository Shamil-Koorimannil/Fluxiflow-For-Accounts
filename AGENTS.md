# AGENTS.md

Project: **Books** (working name): a simple, multi-brand, multi-currency accounting web app in the spirit of Zoho Books, deliberately less complicated.
**Strict double-entry accounting underneath, very simple UX on top.**

Read this whole file before every task. `backend/AGENTS.md` and `frontend/AGENTS.md` add area-specific rules.

## 1. Source-of-truth docs (read what your task needs)

| Doc | Authority for |
|---|---|
| `docs/01-prd.md` | Scope, MVP, non-goals, personas |
| `docs/02-domain-model.md` | Entities, ledger, posting rules, state machines. **The accounting authority.** |
| `docs/03-ux-principles.md` | Navigation, screen specs, copy glossary, UX targets |
| `docs/04-architecture.md` | Stack, repo layout, module boundaries, API conventions, ADRs |
| `docs/05-testing-and-dod.md` | Test strategy, ledger invariants, Definition of Done |
| `docs/tasks/` | One file per phase. `STATUS.md` tracks progress. `README.md` explains the task protocol |
| `docs/open-questions.md` | Unresolved decisions. Add here instead of guessing |

If code and docs disagree: **stop, flag it in the PR, do not silently change either.**
Unsure about an accounting rule? Do not guess. Add it to `docs/open-questions.md` and say so in the PR.

## 2. Stack

- Backend: Python 3.12, Django 5, Django REST Framework, drf-spectacular (OpenAPI), Celery + Redis, PostgreSQL 16, WeasyPrint (PDF), openpyxl (Excel), pytest-django, Hypothesis, factory_boy, ruff, mypy (django-stubs)
- Frontend: React 18 + TypeScript (strict) + Vite, Tailwind + shadcn/ui, TanStack Query + Table, React Hook Form + Zod, Vitest, Playwright
- API client: generated from OpenAPI with orval into `frontend/src/api/generated` (never hand-edit)
- Files: S3-compatible storage (MinIO locally). Email: Mailpit locally

## 3. Commands (all from repo root)

```
make setup        # install deps, start docker services, migrate, seed dev data
make dev          # backend + frontend + worker
make test         # pytest + vitest
make e2e          # playwright
make lint         # ruff + eslint + prettier --check
make typecheck    # mypy + tsc --noEmit
make migrate      # apply migrations
make migrations   # makemigrations (then review the file!)
make openapi      # regenerate schema + TS client (commit the result)
make check        # lint + typecheck + test. MUST pass before every PR
```

## 4. Accounting rules (non-negotiable)

1. **Money is `Decimal`, never `float`.** Use the `Money` value object. DB: `NUMERIC(19,4)`; rates `NUMERIC(20,10)`. Rounding: `ROUND_HALF_UP` to the currency's decimal places (see domain model section 6).
2. **The ledger is written only by `ledger.services.posting`.** No other code creates, updates or deletes `Journal` or `JournalLine`. Documents (invoices, bills...) call the posting service.
3. **Posted journals are immutable.** Corrections are a reversal plus a new journal, linked. Users edit *documents*; services do reverse-and-repost (section 10 of the domain model). Never `UPDATE`/`DELETE` ledger rows.
4. **Every journal balances**, in functional currency, in reporting currency, **and per brand** (the posting service adds inter-brand clearing lines automatically).
5. **Every business row carries `entity_id`.** Use `EntityOwnedModel` and `EntityScopedManager`. Never write a query that can cross entities.
6. **Brand is required on every journal line.** Department optional unless the entity setting `department_required` is on.
7. **Period locks** are checked inside the posting service. Never bypass them.
8. **Document numbers** come from `sequences.services.next_number()` (row-locked, gap-free), assigned **when a document is issued**, not at draft creation.
9. **Three amounts on every journal line**: transaction currency, entity functional currency, group reporting currency, each with its rate, stored at posting time. Never recompute history from current rates.
10. **No hard-coded IDs, currencies, tax rates or accounts.** Use `AccountMapping` keys (e.g. `accounts_receivable`, `fx_gain_loss`) and entity settings.
11. **Every state-changing service call writes an audit event** (`audit.record`).
12. **Posting endpoints accept an `Idempotency-Key`** header and are safe to retry.
13. Store timestamps in UTC. Accounting dates are plain `date` fields in the entity's timezone.
14. **Reports read from the ledger only** (plus documents for aging). Never from cached totals on documents.

## 5. Architecture rules

- Backend layering per Django app: `models.py` (data + invariants) -> `services.py` (all writes and business logic) -> `selectors.py` (all reads/queries) -> `api/` (thin serializers, views, urls). **No business logic in views, serializers or signals.**
- Wrap multi-row writes in `transaction.atomic`. Lock rows with `select_for_update` where concurrency matters (sequences, document edits, allocations).
- Apps may depend only in the direction shown in `docs/04-architecture.md`. `ledger` must not import from `sales` or `purchases`.
- API: `/api/v1/...`, money as decimal **strings**, dates ISO-8601, errors as `{code, message, fields}`. See architecture doc.
- Editing documents uses optimistic concurrency (`version` field, 409 on mismatch).
- Frontend feature code lives in `frontend/src/features/<module>`; shared UI only in `frontend/src/components` (the design system). No new UI or state libraries without an ADR in `docs/04-architecture.md`.
- Every endpoint: default-deny permission class, explicit role check, entity scoping, OpenAPI annotation.

## 6. UX rules (summary; full spec in `docs/03-ux-principles.md`)

- Six top-level menus only: Home, Sales, Purchases, Banking, Reports, Settings. Accountant tools sit behind Accountant mode.
- Plain language. No "debit/credit/journal/account" in default (non-accountant) screens. Use the glossary in the UX doc.
- Primary forms show **7 fields or fewer**; everything else under "More options" (collapsed).
- Targets: create invoice <= 60 s, record expense <= 15 s, any report <= 3 clicks, dashboard < 2 s.
- Every list has an empty state with one clear action. Every report has PDF/Excel/CSV download.

## 7. Task workflow

1. Open the task in `docs/tasks/phase-XX-*.md`. Check its **Depends on** are `Done` in `docs/tasks/STATUS.md`. If not, stop.
2. Branch: `task/T2.3-posting-service`. One task = one branch = one PR.
3. For tasks touching the ledger, permissions or migrations, write a short plan (<= 10 bullets) at the top of the PR description first.
4. Implement in small commits. Do only what the task says. Put follow-ups in `docs/tasks/BACKLOG.md`.
5. Write tests as you go (see Definition of Done).
6. Run `make check`. Fix everything.
7. Update docs if behavior or rules changed. Set the task to `In review` in `STATUS.md`.
8. Open the PR with `.github/pull_request_template.md` filled in.

## 8. Definition of Done (short)

Acceptance criteria met | tests added and passing | `make check` clean | migrations included and reversible where possible | OpenAPI regenerated | docs updated | audit events + permissions covered | no TODOs left without a BACKLOG entry | UX targets met for screens.

Full checklist: `docs/05-testing-and-dod.md`.

## 9. Never do

- Use floats for money, or compute money in JavaScript beyond display formatting.
- Edit or delete posted ledger rows, or write ledger rows outside the posting service.
- Query business tables without the entity scope.
- Hand-edit `frontend/src/api/generated`, or edit an already-applied migration.
- Add dependencies, new modules, or new top-level menus without an ADR / approval.
- Put secrets, real customer data or PII in code, fixtures, logs or test snapshots.
- Weaken, skip or delete a test to make CI pass. If a test is wrong, explain why in the PR.
- Expand scope beyond the task, or "improve" unrelated code.
