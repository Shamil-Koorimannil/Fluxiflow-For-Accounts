# Phase 8 - Onboarding, hardening and launch (MVP)

### T8.1 - Onboarding wizard and sample data
- Type: Agent
- Depends on: T1.3, T2.1, T2.9, T1.4
- Parallel-safe: yes
- Goal: Productive in 5 minutes.
- Deliverables: Wizard (company, functional currency, brands + currencies, departments, categories template, optional opening balances/import, invite team), "load sample data" toggle (seed scenario), empty-state audit across the app.
- Acceptance: A new user reaches a working dashboard in <= 5 min; every empty list offers one clear action.

### T8.2 - E2E critical flows
- Type: Agent
- Depends on: T4.4, T5.3, T6.4, T7.5
- Parallel-safe: yes
- Goal: Protect the flows that matter.
- Deliverables: Playwright suite for the 10 flows in `docs/05` section 4 (smoke subset on every PR, full nightly).
- Acceptance: All flows green in CI; timing and click-count assertions for invoice and expense flows.

### T8.3 - Ledger integrity checks
- Type: Agent + human review
- Depends on: T7.7
- Parallel-safe: yes
- Goal: Detect any corruption immediately.
- Deliverables: Management command + nightly Celery job: every journal balanced (functional, reporting, per brand), trial balance zero, AR/AP tie-outs, no orphan journals, no sequence gaps; alert on failure; admin status page.
- Acceptance: Injecting a fault in a test DB makes the job fail loudly with details.
- Review: Human.

### T8.4 - Security hardening
- Type: Agent + human review
- Depends on: T1.4, T8.2
- Parallel-safe: yes
- Goal: Safe to put real data in.
- Deliverables: Permission matrix tests across every endpoint, OWASP review, CSP and secure cookies, rate limits, dependency audit in CI, **Postgres row-level security on `entity_id`**, least-privilege DB roles, encrypted backups and a documented restore drill.
- Acceptance: Cross-entity access impossible even with a bypassed manager; restore drill completed and logged.
- Review: Human (security).

### T8.5 - Performance
- Type: Agent
- Depends on: T7.5
- Parallel-safe: yes
- Goal: Stay fast at scale.
- Deliverables: Benchmark dataset (>= 1M journal lines), query plans, index tuning, a daily account balance snapshot table only if needed, pagination review.
- Acceptance: Dashboard < 2 s, reports < 3 s, lists < 1 s at benchmark size.

### T8.6 - Observability and deployment
- Type: Agent
- Depends on: T0.4
- Parallel-safe: yes
- Goal: Run it in production.
- Deliverables: Sentry, structured logs, health checks, basic metrics, staging and production deploy pipelines (target per open question Q9), backup schedule, `docs/runbook.md`.
- Acceptance: A deploy from main reaches staging automatically; rollback documented and tested.

### T8.7 - UX acceptance pass
- Type: Agent + human
- Depends on: T8.1, T8.2
- Parallel-safe: no
- Goal: Prove the "simple" promise.
- Deliverables: Run the timed flows, a usability session with 3-5 real users, fix top issues, update `docs/03` with learnings.
- Acceptance: All targets in `docs/03` section 10 met or consciously waived with reasons.
