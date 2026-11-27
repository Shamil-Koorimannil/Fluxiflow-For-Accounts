# backend/AGENTS.md

Applies to everything under `backend/`. Root `AGENTS.md` still applies.

## Layout
```
backend/
  config/                 # settings (base/dev/test/prod), urls, celery
  apps/
    core/                 # base models, Money, utils, permissions, errors
    accounts/             # users, auth, memberships, roles
    orgs/                 # Group, Entity, Brand, Department, settings
    coa/                  # Account, AccountMapping, categories
    currency/             # Currency, ExchangeRate, conversion
    tax/                  # TaxRate, TaxGroup, tax calculation
    ledger/               # Journal, JournalLine, posting service, periods
    sequences/            # NumberSequence, next_number
    audit/                # AuditEvent
    contacts/  catalog/   # customers/vendors, items
    sales/  purchases/    # invoices, quotes, credit notes, bills, expenses...
    banking/              # bank accounts, imports, reconciliation
    reports/              # selectors + exporters (read-only on ledger)
    documents/            # PDF rendering, attachments, email
    imports/              # CSV import/export framework
  tests/                  # cross-app integration + property tests
```

## Rules
- Type hints on all functions. `mypy` strict for `ledger`, `core`, `tax`, `currency`.
- Business logic in `services.py`; reads in `selectors.py`; views stay thin.
- Services take explicit arguments (entity, user, data) and return domain objects. They never read `request`.
- Tests live in `apps/<app>/tests/`. Use factories, not hand-built fixtures. Mark slow tests `@pytest.mark.slow`.
- Ledger/tax/currency code: table-driven tests plus Hypothesis property tests. Coverage >= 95% for these apps, >= 85% elsewhere.
- Migrations: small, one concern each, reviewed by hand. Data migrations are idempotent. Never edit an applied migration.
- DB constraints are the last line of defense (CHECK, UNIQUE, deferred balance trigger). Add them; don't rely only on Python.
- Celery tasks are idempotent and take IDs, not objects.
- Log with structlog. Never log tokens, email bodies, or amounts tied to personal names.
