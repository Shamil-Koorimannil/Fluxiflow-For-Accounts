# Tasks: how to run the build with Codex and other agents

One task = one branch = one PR. Tasks live in `phase-XX-*.md`; progress lives in `STATUS.md` (generated list, edited by hand as work moves). Follow-ups go to `BACKLOG.md`.

## Task format
```
### T2.3 - Title
- Type: Agent | Human | Agent + human review
- Depends on: task IDs
- Parallel-safe: yes/no (can it run alongside other tasks?)
- Goal: one sentence
- Deliverables: concrete files/features
- Acceptance: testable criteria
- Review: who must review (if more than the default)
```

## Status values
`Todo` -> `In progress` -> `In review` -> `Done` (or `Blocked`, with a note).

## Prompt template for Codex (implementation)
```
Read AGENTS.md (and backend/AGENTS.md or frontend/AGENTS.md as relevant).
Execute task {ID} from docs/tasks/{phase-file}.md.

1. Check its "Depends on" tasks are Done in docs/tasks/STATUS.md. If not, stop and say so.
2. Read the docs the task refers to (domain model sections, UX spec, architecture).
3. If the task touches the ledger, permissions or migrations, put a plan (<= 10 bullets) at the top of the PR description.
4. Implement only this task. Put follow-ups in docs/tasks/BACKLOG.md.
5. Write the tests listed in the acceptance criteria. Run `make check` until clean.
6. Update docs if behavior changed. Set the task to "In review" in STATUS.md.
7. Open the PR using .github/pull_request_template.md and tick each acceptance criterion.
If a rule is unclear, add it to docs/open-questions.md and say so in the PR. Do not guess accounting rules.
```

## Prompt template for the reviewer agent
```
You are reviewing the PR for task {ID}. Read AGENTS.md, the task file, and the relevant docs.
Review for: (1) every acceptance criterion actually met and tested; (2) violations of AGENTS.md section 4 (accounting rules) and section 9 (never do); (3) money handled as Decimal with correct rounding; (4) ledger writes only via the posting service, journals balanced (functional, reporting, per brand); (5) entity scoping and permissions on every endpoint; (6) race conditions (row locks, idempotency, versions); (7) migrations safe and reversible; (8) UX targets and glossary; (9) tests weakened, skipped or tautological.
Output: blocking issues, non-blocking suggestions, and missing tests. Do not rewrite the PR.
```

## Running agents in parallel
Use git worktrees so agents do not collide:
```
git worktree add ../books-T3.1 -b task/T3.1-contacts main
```
Only run tasks in parallel when both are marked **Parallel-safe** and neither depends on the other. Merge in dependency order; rebase before merging.

## Suggested parallel lanes (after Phase 2 core is Done)
| Lane | Tasks |
|---|---|
| Sales | T4.1 -> T4.2, T4.3, T4.4 ... |
| Purchases | T5.1 -> T5.2, T5.3 ... |
| Banking | T6.1 -> T6.2 -> T6.3 -> T6.4 |
| Reports | T7.1 -> T7.4, T7.5, T7.6 ... |
| Frontend foundations | T3.4, T3.5, design-system additions |
Phases 0 and 1 are mostly sequential. Phase 2 (ledger) is sequential and gets the most human review.

## MVP cut
Phases 0-1, Phase 2 (T2.1-T2.8, T2.10), Phase 3, Phase 4 (T4.1-T4.4), Phase 5 (T5.1-T5.3), Phase 7 (T7.1-T7.5, T7.7), Phase 8 (T8.1-T8.3). Then widen: banking, recurring, remaining reports, hardening, Phase 9+.

## Human tasks
T0.1, T0.2, T0.7 need you (and ideally an accountant). Everything labelled "human review" must not be merged on agent review alone.
