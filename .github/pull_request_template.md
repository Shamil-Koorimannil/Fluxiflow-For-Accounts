## Task
ID and title (e.g. `T2.3 Posting service`):

## Plan (required for ledger / permissions / migrations)
- 

## What changed
- 

## Acceptance criteria
- [ ] (copy from the task file and tick each)

## Checklist
- [ ] `make check` passes
- [ ] Tests added: unit / integration / property (ledger) / e2e (UI flows)
- [ ] Migrations included, reviewed, reversible where possible
- [ ] `make openapi` run and committed
- [ ] Permissions + entity scoping covered by tests
- [ ] Audit events written for state changes
- [ ] Docs updated (domain model / UX / architecture) if rules changed
- [ ] UX targets met (field count, steps, timing) for screens touched
- [ ] STATUS.md updated
- [ ] No secrets / PII, no skipped tests

## Ledger-touching PRs only
- [ ] Only `ledger.services.posting` writes journals
- [ ] Journal balanced: functional, reporting, per brand (tests prove it)
- [ ] Edit/void path uses reverse-and-repost
- [ ] Period lock respected

## Notes for reviewer / open questions
