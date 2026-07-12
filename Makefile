# SixEyes v3 — canonical task surface.
# Contributors and CI run identical commands through this file.

BACKEND := backend
FRONTEND := frontend

.DEFAULT_GOAL := help
.PHONY: help setup lock lock-backend lock-frontend lint type test test-unit test-arch up down migrate docs-validate clean

help: ## Show available tasks
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-16s\033[0m %s\n", $$1, $$2}'

setup: ## Install backend + frontend deps and pre-commit hooks (requires network)
	cd $(BACKEND) && uv sync --all-extras --dev
	cd $(FRONTEND) && pnpm install --frozen-lockfile
	uv run --project $(BACKEND) pre-commit install

lock-backend: ## Generate/refresh committed backend lock (uv.lock); requires network
	cd $(BACKEND) && uv lock

lock-frontend: ## Generate/refresh committed frontend lock; requires frontend/package.json (Phase 0.5)
	cd $(FRONTEND) && pnpm install --lockfile-only

lock: lock-backend lock-frontend ## Both locks; fully usable once the frontend skeleton exists (Phase 0.5)

lint: ## Ruff lint + format check + import-linter boundary contracts
	cd $(BACKEND) && uv run ruff check .
	cd $(BACKEND) && uv run ruff format --check .
	cd $(BACKEND) && uv run lint-imports
	cd $(FRONTEND) && pnpm run lint

type: ## Static type checking (mypy strict, tsc)
	cd $(BACKEND) && uv run mypy app
	cd $(FRONTEND) && pnpm run typecheck

test: test-unit test-arch ## Run the full offline test gate
	cd $(BACKEND) && uv run pytest --cov -m "contract or unit or architecture"
	cd $(FRONTEND) && pnpm run test

test-unit: ## Backend unit tests only
	cd $(BACKEND) && uv run pytest -m unit

test-arch: ## Architecture + non-execution guard tests
	cd $(BACKEND) && uv run pytest -m architecture

up: ## Start local services (Postgres/Redis/MinIO) via docker compose
	docker compose up -d

down: ## Stop local services
	docker compose down

migrate: ## Apply database migrations (alembic upgrade head)
	cd $(BACKEND) && uv run alembic upgrade head

migrate-down: ## Revert database migrations to the base revision (alembic downgrade base)
	cd $(BACKEND) && uv run alembic downgrade base

migration-check: ## Static migration policy gate: protected tables, raw SQL, money, UTC
	cd $(BACKEND) && uv run python ../tools/migration_check.py

migration-test: ## Integration tests: upgrade/downgrade round-trip vs real PostgreSQL
	@if [ -z "$$SIXEYES_TEST_POSTGRES_ADMIN_URL" ]; then \
		echo "ERROR: SIXEYES_TEST_POSTGRES_ADMIN_URL is not set."; \
		echo "  Start the verified Phase 0.2 stack:  make up"; \
		echo "  Then export an admin URL for the test database, e.g.:"; \
		echo "    export SIXEYES_TEST_POSTGRES_ADMIN_URL=postgresql+psycopg://\$$POSTGRES_USER:\$$POSTGRES_PASSWORD@localhost:5432/\$$POSTGRES_DB"; \
		echo "  (no default DSN or password is provided by design)"; \
		exit 1; \
	fi
	cd $(BACKEND) && uv run --extra infra pytest -m integration

docs-validate: ## Validate architecture document-ID references and schema parity
	cd $(BACKEND) && uv run python -m tools.docs_validation

clean: ## Remove caches and build artifacts
	find . -type d -name "__pycache__" -prune -exec rm -rf {} +
	rm -rf $(BACKEND)/.pytest_cache $(BACKEND)/.mypy_cache $(BACKEND)/.ruff_cache
