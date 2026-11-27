# Books: AI-agent build package

Everything Codex (and other agents) need to build a simple, multi-brand, multi-currency accounting app, "Zoho Books but less complicated".

## What is here
```
AGENTS.md                      # Rules every agent reads first (root)
backend/AGENTS.md              # Django/ledger-specific rules
frontend/AGENTS.md             # React/UX-specific rules
.github/pull_request_template.md
docs/
  01-prd.md                    # Scope, personas, MVP, metrics
  02-domain-model.md           # Accounting authority: ledger, posting rules, FX, edits, split-readiness
  03-ux-principles.md          # Navigation, screen specs, glossary, targets
  04-architecture.md           # Stack, module boundaries, API conventions, ADRs
  05-testing-and-dod.md        # Ledger invariants, CI gates, Definition of Done
  open-questions.md            # Decisions still needed
  tasks/
    README.md                  # Task protocol + Codex prompt templates + parallel lanes
    STATUS.md                  # Progress tracker (all tasks)
    BACKLOG.md                 # Follow-ups
    phase-00 ... phase-10      # Task-wise plan with deliverables and acceptance criteria
```

## How to start
1. Create a new Git repo and copy this folder's contents to its root. Commit.
2. Answer the questions in `docs/open-questions.md` (at minimum Q1-Q5). This is task **T0.1**.
3. Ask your accountant to review `docs/02-domain-model.md` (**T0.2**). Phase 2 must not start without it.
4. Run **T0.3** (scaffold) with Codex using the prompt template in `docs/tasks/README.md`. Then T0.4, T0.5, T0.6 in parallel worktrees.
5. Approve the four prototype screens (**T0.7**) before building real UI.
6. Work through the phases in order of `docs/tasks/STATUS.md`. One task = one branch = one PR. Use a second agent for review, and a human for anything marked "human review".

## First Codex prompt (copy-paste)
```
Read AGENTS.md. Execute task T0.3 (Monorepo scaffold) from docs/tasks/phase-00-foundation.md.
Follow the task workflow in AGENTS.md section 7. Open a PR when `make check` passes.
```
