# SixEyes v3 — canonical task surface.
# Contributors and CI run identical commands through this file.

BACKEND := backend
FRONTEND := frontend

.DEFAULT_GOAL := help
.PHONY: help setup lock lock-backend lock-frontend lint type test test-unit test-arch test-architecture test-contract up down migrate migrate-down migration-check migration-test docs-validate secret-scan clean

# Frontend steps are Phase 0.5. Until frontend/package.json exists they are skipped, so
# every backend quality gate runs green from the repository root without pnpm installed.
# A failing frontend command (once present) still propagates a nonzero exit, because the
# `if ...; then <cmd>; fi` compound returns <cmd>'s exit status.

help: ## Show available tasks
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-16s\033[0m %s\n", $$1, $$2}'

setup: ## Install backend + frontend deps and pre-commit hooks (requires network)
	cd $(BACKEND) && uv sync --all-extras --dev
	@if [ -f $(FRONTEND)/package.json ]; then cd $(FRONTEND) && pnpm install --frozen-lockfile; else echo "frontend/ skeleton not present (Phase 0.5) — skipping frontend install"; fi
	uv run --project $(BACKEND) pre-commit install

lock-backend: ## Generate/refresh committed backend lock (uv.lock); requires network
	cd $(BACKEND) && uv lock

lock-frontend: ## Generate/refresh committed frontend lock; requires frontend/package.json (Phase 0.5)
	@if [ -f $(FRONTEND)/package.json ]; then cd $(FRONTEND) && pnpm install --lockfile-only; else echo "frontend/ skeleton not present (Phase 0.5) — skipping frontend lock"; fi

lock: lock-backend lock-frontend ## Both locks; fully usable once the frontend skeleton exists (Phase 0.5)

lint: ## Ruff lint + format check + import-linter boundary contracts (frontend when present)
	cd $(BACKEND) && uv run ruff check .
	cd $(BACKEND) && uv run ruff format --check .
	cd $(BACKEND) && uv run lint-imports
	@if [ -f $(FRONTEND)/package.json ]; then cd $(FRONTEND) && pnpm run lint; else echo "frontend/ skeleton not present (Phase 0.5) — skipping frontend lint"; fi

type: ## Static type checking (mypy strict on app + migrations; tsc when present)
	cd $(BACKEND) && uv run mypy app migrations
	@if [ -f $(FRONTEND)/package.json ]; then cd $(FRONTEND) && pnpm run typecheck; else echo "frontend/ skeleton not present (Phase 0.5) — skipping frontend typecheck"; fi

# ONE pytest invocation. Two things were wrong before, and both are easy to reintroduce:
#
#   1. `test: test-unit test-arch` declared prerequisites AND then re-ran a superset, so unit
#      and architecture tests executed TWICE and only the third invocation carried --cov. The
#      committed fail_under=90 floor (DECISION D-8) was enforced on the last of three runs.
#
#   2. That third command filtered on `-m "contract or unit or architecture"`, which DESELECTED
#      the integration category outright — `make test` never even collected it. A "full offline
#      gate" was quietly running a strict subset of the suite. There is no marker filter now:
#      the whole suite is collected, and the integration tests skip THEMSELVES, visibly, with
#      their reason. Skipped-with-a-reason is honest; deselected-and-invisible is not.
#
# MIGTEST_POSTGRES_ADMIN_URL is cleared for this recipe only. Without that, `make test` would
# silently become a live-database run for any operator who happens to have it exported — the
# meaning of the gate would depend on their shell. `make migration-test` remains the sole
# explicit live-PostgreSQL path.
test: ## Run the complete offline suite ONCE, with coverage (frontend when present)
	cd $(BACKEND) && MIGTEST_POSTGRES_ADMIN_URL= uv run pytest --cov
	@if [ -f $(FRONTEND)/package.json ]; then cd $(FRONTEND) && pnpm run test; else echo "frontend/ skeleton not present (Phase 0.5) — skipping frontend test"; fi

test-unit: ## Backend unit tests only
	cd $(BACKEND) && uv run pytest -m unit

test-arch: ## Architecture + non-execution guard tests
	cd $(BACKEND) && uv run pytest -m architecture

test-architecture: test-arch ## Alias for test-arch

test-contract: ## Contract / JSON-Schema parity tests only
	cd $(BACKEND) && uv run pytest -m contract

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
	@if [ -z "$$MIGTEST_POSTGRES_ADMIN_URL" ]; then \
		echo "ERROR: MIGTEST_POSTGRES_ADMIN_URL is not set."; \
		echo "  Start the verified Phase 0.2 stack:  make up"; \
		echo "  Then export an admin URL pointing at the *maintenance* database, e.g.:"; \
		echo "    export MIGTEST_POSTGRES_ADMIN_URL=postgresql+psycopg://\$$POSTGRES_USER:\$$POSTGRES_PASSWORD@localhost:5432/postgres"; \
		echo "  (deliberately NON-SIXEYES_ so it never enters the runtime profile;"; \
		echo "   no default DSN or password is provided by design)"; \
		exit 1; \
	fi
	cd $(BACKEND) && uv run --extra infra pytest -m integration

docs-validate: ## Validate that every architecture document ID cited by source exists in frozen authority
	cd $(BACKEND) && uv run python ../tools/docs_validation.py

secret-scan: ## Fail closed on plaintext secrets in tracked files (stdlib scanner; never reads .env*)
	cd $(BACKEND) && uv run python ../tools/secret_scan.py

clean: ## Remove caches and build artifacts
	find . -type d -name "__pycache__" -prune -exec rm -rf {} +
	rm -rf $(BACKEND)/.pytest_cache $(BACKEND)/.mypy_cache $(BACKEND)/.ruff_cache
