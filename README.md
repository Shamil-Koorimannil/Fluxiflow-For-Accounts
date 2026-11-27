# Books

Books is a multi-brand, multi-currency accounting app. This scaffold contains the
Django API, React frontend and local development services.

## Local development

Use a POSIX environment (Linux, macOS, or WSL) with Python 3.12, Node.js 22 and
npm, GNU Make, and Docker with Compose v2 and a running Docker engine.

```sh
make setup && make dev
```

Setup creates `.env` from `.env.example` on the first run, installs dependencies,
starts Postgres, Redis, MinIO and Mailpit, and applies migrations. Development
data is tracked in [Q11](docs/open-questions.md). Dev starts Django, Vite and
the Celery worker. Press Ctrl+C to stop them. Run `docker compose down` to stop
the local services while retaining their data.

| Service | Local URL |
| --- | --- |
| Frontend | http://127.0.0.1:5173/ |
| Django liveness | http://127.0.0.1:8000/healthz |
| PostgreSQL readiness | http://127.0.0.1:8000/readyz |
| MinIO console | http://127.0.0.1:9001/ |
| Mailpit inbox | http://127.0.0.1:8025/ |

`/healthz` checks that Django is responding. `/readyz` returns HTTP 503 when
PostgreSQL is unavailable. The example credentials are for local development.

## Checks and changes

| Command | Purpose |
| --- | --- |
| `make check` | Run lint, type checks and tests before a PR |
| `make lint` | Run Ruff, ESLint and Prettier |
| `make typecheck` | Run mypy and TypeScript |
| `make test` | Run pytest and Vitest |
| `make e2e` | Install Chromium for Playwright and run the frontend smoke test |
| `make migrate` | Apply database migrations |
| `make migrations` | Generate migrations for review |
| `make openapi` | Generate the OpenAPI schema and TypeScript client |

On Linux, install Playwright's Chromium system dependencies if the host lacks
them. See [AGENTS.md](AGENTS.md) for project rules and
[task status](docs/tasks/STATUS.md) for the implementation plan.
