# Phase 1 - Platform core

Goal: users, tenancy, dimensions and shared utilities.

### T1.1 - Authentication
- Type: Agent
- Depends on: T0.3, T0.4
- Parallel-safe: yes
- Goal: Secure sign-up and sign-in.
- Deliverables: Sign-up, login/logout, email verification, password reset (Mailpit locally), session cookies + CSRF, Argon2, rate limiting, login UI.
- Acceptance: Tests for happy and abuse paths; no enumeration of emails; sessions expire/rotate.

### T1.2 - Group and Entity, entity scoping
- Type: Agent + human review
- Depends on: T1.1
- Parallel-safe: no
- Goal: Tenancy foundation (v1: one entity).
- Deliverables: `Group`, `Entity` models; `EntityOwnedModel`, `EntityScopedManager`; middleware resolving the current entity; bootstrap on signup; company profile settings page; model-scan test.
- Acceptance: Unscoped queries on business models raise; a test fails if a business model lacks `entity`; cross-entity access impossible in API tests.
- Review: Human (architecture).

### T1.3 - Brands and Departments
- Type: Agent
- Depends on: T1.2
- Parallel-safe: yes
- Goal: The two dimensions, required where specified.
- Deliverables: `Brand` (name, code, default currency, letterhead fields, invoice prefix, `future_entity_id`), `Department`; Settings CRUD (API + UI); user default brand; `department_required` setting; a `Dimensions` dataclass used by services and validated in one place.
- Acceptance: Cannot deactivate a brand/department with open documents; validation errors are plain-language; OpenAPI updated.

### T1.4 - Users, invites, roles and permissions
- Type: Agent + human review
- Depends on: T1.2
- Parallel-safe: yes
- Goal: Role-based access, default deny.
- Deliverables: `Membership` (role, reserved scope), roles per `docs/02` section 15, DRF permission classes, invite-by-email flow, Team settings UI.
- Acceptance: Permission matrix test covers every role x endpoint group; default-deny test fails for any endpoint without declared permissions.
- Review: Human (security).

### T1.5 - Audit log
- Type: Agent
- Depends on: T1.2
- Parallel-safe: yes
- Goal: Append-only record of all state changes.
- Deliverables: `AuditEvent`, `audit.record()` service, DB trigger blocking UPDATE/DELETE, Accountant-mode viewer with filters (actor, object, date).
- Acceptance: Every service in later tasks can call `audit.record`; events immutable; viewer paginated.

### T1.6 - Money, currency and rounding utilities
- Type: Agent + human review
- Depends on: T0.3
- Parallel-safe: yes
- Goal: One correct implementation of money.
- Deliverables: `Money` value object, Decimal context, rounding per `Currency.decimal_places`, `Currency` model + ISO 4217 seed, DRF money field (decimal strings), frontend `lib/money` formatting.
- Acceptance: Table-driven tests including JPY (0 dp), USD (2), KWD (3), half-up edge cases; Hypothesis tests for add/sub/convert round-trips; no float anywhere (lint rule).
- Review: Human (accounting logic).

### T1.7 - Document number sequences
- Type: Agent
- Depends on: T1.2, T1.3
- Parallel-safe: yes
- Goal: Gap-free, race-safe numbering.
- Deliverables: `NumberSequence`, `next_number(entity, doc_type, brand, date)`, pattern engine (`{BRAND}`, `{YYYY}`, `{seq:05d}`), reset policy, Settings UI.
- Acceptance: 50-thread concurrency test yields no gaps or duplicates; numbering rules follow open question Q4 decision.

### T1.8 - Global filter bar
- Type: Agent
- Depends on: T0.8, T1.3
- Parallel-safe: yes
- Goal: Brand, Department, Period and Display currency everywhere.
- Deliverables: Filter bar UI, `useGlobalFilters()` (URL-synced, persisted per user), backend `ReportFilter` dataclass + parsing helper, period presets.
- Acceptance: Reloading or sharing a URL restores filters; invalid values rejected with clear errors.

### T1.9 - Accountant mode
- Type: Agent
- Depends on: T0.8, T1.4
- Parallel-safe: yes
- Goal: Hide complexity unless needed.
- Deliverables: Role-based/toggle mode, conditional menus (Chart of accounts, Journals, Audit log, Periods), backend permission checks mirroring the UI.
- Acceptance: Staff/Viewer never see accountant screens or can call their APIs.
