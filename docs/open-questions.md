# Open questions

Agents: add new questions here instead of guessing. Humans: answer and move to "Decided".

## Open
| # | Question | Why it matters | Needed by |
|---|---|---|---|
| Q1 | Which market/tax regime first (e.g. GST, VAT, US sales tax)? | Tax engine configuration, invoice legal fields, T9.1 | T2.5 |
| Q2 | Functional currency of the entity and the list of brands with their default currencies | Seed data, onboarding, FX tests | T0.1 |
| Q3 | Fiscal year start month | Periods, reports | T2.4 |
| Q4 | Any legal invoice-numbering rules (no gaps, per-brand prefixes, per-fiscal-year reset)? | Sequence patterns | T1.7 |
| Q5 | Exchange-rate source for the automatic feed (provider), or manual only at first? | T2.6 | T2.6 |
| Q6 | Does the accountant want accrual only at launch, or cash-basis P&L too? | T9.10 scope | T7.5 |
| Q7 | Who approves edits to posted documents (any Staff, or Accountant only)? | Permissions matrix | T1.4 |
| Q8 | Expected data volume (documents/month, users) | Performance targets, hosting | T8.5 |
| Q9 | Hosting target (AWS, Railway, Fly.io, on-prem)? | T8.6 | T8.6 |
| Q10 | Do brands share one bank account sometimes? | Inter-brand clearing rules (domain model section 5) | T2.3 |
| Q11 | What development data should T0.3 seed before the accounting models exist? | Root make setup calls for dev data. The Acme Group scenario needs models introduced in later tasks. | T0.3 |
| Q12 | Should T0.3 commit a generated client for the operational health check, or should T0.5 land the first generated artifacts? | The root workflow asks for generation while T0.5 owns the client pipeline and sample endpoint. | T0.5 |

## Decided
| Q1 | GST first
| Q2 | All currencies, defaulted by INR
| Q3 | Can change, defaulted by te Financial Year in india
| Q4 | Add month and year prefix
| Q5 | manual first
| Q6 | Both accrual and cash
| Q7 | Currently the Owner of the entity, whoever have the owner email.
| Q8 | yes
| Q9 | Hostinger vps
| Q10 | Yes
