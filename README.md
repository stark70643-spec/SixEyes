# SixEyes v3 — Runtime Monorepo

**Status:** `IMPLEMENTATION — Milestone 0 (Repository Foundation)`
**Primary markets:** `NQ` and `GC`
**Automatic execution:** `PROHIBITED`

This repository is the executable implementation of the SixEyes v3 **Frozen RC1**
architecture. The architecture is the highest authority; this repository conforms
to it and never redesigns it.

## Permanent boundaries (constitutional)

```text
Signal ≠ Trade
Suggested position ≠ Confirmed position
No order routing
No automated execution
No automatic Trade closing
No automatic Strategy promotion
AI assists; AI never governs
Deterministic risk is authoritative
Credentials never leave the Vault in plaintext
```

These are enforced structurally (package boundaries) and by tests
(`backend/app/tests/architecture`), not by convention alone.

## Layout

```text
backend/    Python 3.13 · FastAPI · Pydantic v2 · SQLAlchemy 2 · Alembic
frontend/   React · TypeScript · Vite   (skeleton only in Milestone 0)
schemas/    Language-neutral canonical JSON Schemas
docs/       Architecture links + Architecture Decision Records (ADRs)
tools/      Repository tooling (docs validation, etc.)
```

The backend layer boundaries (`core / domain / infrastructure / services / api /
models / repositories / schemas / workers`) are fixed by
`REPOSITORY_TOPOLOGY §4` and must not be reorganized.

## Governance

- `BUILD_LOG.md` — append-only record of every decision, dependency, and change.
- `MILESTONE_0_CHECKLIST.md` — task-by-task status for the current milestone.
- A milestone is not complete until every checklist task is Completed and verified
  by tests. The next milestone does not begin before then.
- Architecture problems are raised as an **Architecture Change Request (ACR)**, not
  fixed by silently editing the architecture.

## Quickstart (once dependencies are locked)

```bash
make setup        # uv sync (backend) + pnpm install (frontend) + pre-commit
make up           # local Postgres / Redis / MinIO via docker compose
make migrate      # apply database migrations
make lint type test   # the full local quality gate (identical to CI)
```

> This session's build environment has network disabled, so `make lock`,
> `make setup`, and `make up` run in your environment. See the VERIFICATION entry
> in `BUILD_LOG.md`.

## Approved tooling decisions

`uv` (Python deps) · `pnpm` (frontend deps) · IN_MEMORY event transport for
Milestones 0–2 (Redis Streams from Milestone 3) · MinIO (local object store) ·
GitHub Actions (CI). See `docs/adr/0001-milestone-0-foundation-decisions.md`.
