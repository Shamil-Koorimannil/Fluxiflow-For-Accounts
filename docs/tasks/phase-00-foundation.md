# Phase 0 - Foundation and spec

Goal: a repo where agents can work safely, and an approved design.

### T0.1 - Finalize PRD and open questions
- Type: Human
- Depends on: none
- Parallel-safe: yes
- Goal: Lock scope and answer the questions that block design.
- Deliverables: `docs/01-prd.md` marked v1.0; each item in `docs/open-questions.md` decided or deferred with an owner.
- Acceptance: Q1-Q5 answered (market/tax, functional currency and brand list, fiscal year, numbering rules, FX source).

### T0.2 - Accountant review of the domain model
- Type: Human (accountant)
- Depends on: T0.1
- Parallel-safe: yes
- Goal: Validate posting rules, FX, rounding, tax and reporting derivations.
- Deliverables: Approved `docs/02-domain-model.md` or a change list applied to it; default Chart of Accounts template agreed.
- Acceptance: Written sign-off in the PR. Phase 2 does not start without it.

### T0.3 - Monorepo scaffold
- Type: Agent
- Depends on: none
- Parallel-safe: no
- Goal: A working full-stack skeleton.
- Deliverables: `backend/` (Django 5 + DRF, settings split, pytest, ruff, mypy, Celery wiring, health endpoints), `frontend/` (Vite + React + TS strict + Tailwind + shadcn/ui + Vitest + Playwright), `docker-compose.yml` (Postgres 16, Redis, MinIO, Mailpit), `Makefile` with every target from AGENTS.md section 3, `.env.example`, root README.
- Acceptance: On a fresh clone, `make setup && make dev` runs; `/healthz` and a frontend page load; `make check` passes.

### T0.4 - CI and pre-commit
- Type: Agent
- Depends on: T0.3
- Parallel-safe: yes
- Goal: Every PR is gated.
- Deliverables: GitHub Actions (lint, typecheck, tests with Postgres service, migration check, OpenAPI drift check, frontend build, import-linter module-boundary contract, E2E smoke), pre-commit hooks, nightly workflow stub.
- Acceptance: A deliberately failing check blocks a test PR; module-boundary violation fails CI.

### T0.5 - OpenAPI to TypeScript client pipeline
- Type: Agent
- Depends on: T0.3
- Parallel-safe: yes
- Goal: Typed API calls end to end.
- Deliverables: drf-spectacular config, orval config, `make openapi`, sample endpoint with generated hook, drift check in CI.
- Acceptance: Changing a serializer without regenerating fails CI; generated code is never hand-edited.

### T0.6 - Design system
- Type: Agent
- Depends on: T0.3
- Parallel-safe: yes
- Goal: Reusable, accessible UI primitives so every screen looks and behaves the same.
- Deliverables: Tailwind tokens (color, spacing, type), components listed in `docs/03` section 12, a `/dev/components` gallery page, usage notes.
- Acceptance: Keyboard accessible with visible focus; MoneyInput handles decimal places per currency; AmountDisplay shows original + equivalent; component tests pass.

### T0.7 - Clickable prototypes of the four key screens
- Type: Agent + human review
- Depends on: T0.1
- Parallel-safe: yes
- Goal: Approve the UX before building real screens.
- Deliverables: Static clickable prototypes in `design/prototypes/` for Dashboard, New invoice, Quick expense, Report page, per `docs/03` section 5, including mobile views.
- Acceptance: Product owner approves in writing; changes folded back into `docs/03`.

### T0.8 - App shell
- Type: Agent
- Depends on: T0.6, T0.7
- Parallel-safe: no
- Goal: The six-menu shell everything plugs into.
- Deliverables: Layout, six-menu navigation, header with search, "+ New" menu and filter-bar skeleton, Accountant-mode-aware menu, responsive behavior, route structure, empty placeholder pages.
- Acceptance: Matches the approved prototype; only six top-level menus; mobile nav works.
