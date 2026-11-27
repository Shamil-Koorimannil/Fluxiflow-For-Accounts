PYTHON ?= python3.12
BACKEND_PYTHON := .venv/bin/python
DJANGO := cd backend && $(BACKEND_PYTHON) manage.py
FRONTEND := npm --prefix frontend

.PHONY: setup dev test e2e lint typecheck migrate migrations openapi check

setup:
	test -f .env || cp .env.example .env
	$(PYTHON) -m venv backend/.venv
	backend/$(BACKEND_PYTHON) -m pip install -r backend/requirements.txt
	$(FRONTEND) install --no-audit --no-fund
	docker compose up -d --wait
	$(MAKE) migrate

dev:
	$(PYTHON) scripts/dev.py

test:
	cd backend && $(BACKEND_PYTHON) -m pytest
	$(FRONTEND) run test

e2e:
	cd frontend && npx playwright install chromium
	$(FRONTEND) run e2e

lint:
	cd backend && $(BACKEND_PYTHON) -m ruff check .
	$(FRONTEND) run lint
	$(FRONTEND) run format:check

typecheck:
	cd backend && $(BACKEND_PYTHON) -m mypy .
	$(FRONTEND) run typecheck

migrate:
	$(DJANGO) migrate

migrations:
	$(DJANGO) makemigrations

openapi:
	$(DJANGO) spectacular --file openapi.yaml --validate
	$(FRONTEND) run openapi

check: lint typecheck test
