# ADR 0001 — Milestone 0 Foundation Decisions

- **Status:** Accepted
- **Date:** 2026-07-12
- **Context milestone:** Milestone 0 — Repository Foundation (closes GAP-001)

## Context

Milestone 0 stands up the executable monorepo, dependency locks, local services,
CI, code quality gates, test runner, and migration tooling. The Frozen RC1
architecture names several tooling choices only as *candidates* ("subject to the
approved implementation specification"). Per `CLAUDE_DO_NOT_INVENT`, these were
surfaced for explicit approval rather than chosen silently.

**Approval provenance (important):**

- **D-1 through D-5** were approved in the user's earlier instruction.
- **D-6 and D-7** were approved in a later, separate instruction. They were **not**
  part of the earlier D-1..D-5 approval.

## Decisions

- **D-1 — Python dependency manager: `uv`** *(approved earlier)*. Committed
  lockfile, reproducible builds. Alternatives (Poetry, pip-tools) rejected.
- **D-2 — Event transport: `IN_MEMORY` for Milestones 0–2** *(approved earlier)*,
  migrating to `REDIS_STREAMS` from Milestone 3; `KAFKA`/`NATS` remain optional
  future transports behind the transport abstraction. Selection only through the
  abstraction (`EventTransportConfig`); no domain code binds a concrete transport.
- **D-3 — Local object storage: MinIO** *(approved earlier)*, the local stand-in
  for the Parquet object store defined in `SIXEYES-DATA-DB-001`.
- **D-4 — CI platform: GitHub Actions** *(approved earlier)*.
- **D-5 — Frontend package manager: `pnpm`** *(approved earlier)* with a committed
  lockfile.
- **D-6 — Backend runtime version** *(approved later; not part of the D-1..D-5
  approval)*. Python 3.13 is the core backend runtime. Future provider adapters may
  use a separate isolated runtime **only** when an officially verified vendor SDK
  requires another supported version. Canonical contracts must remain unchanged.
- **D-7 — Single-source backend tooling configuration** *(approved later; not part
  of the D-1..D-5 approval)*. Use `backend/pyproject.toml` as the single source for
  backend Python tooling configuration (ruff, mypy, pytest, coverage,
  import-linter).

## Consequences

- Reproducible, locked builds; one command surface (`make`) shared by contributors
  and CI.
- Dependency-direction and non-execution boundaries are enforced as tests
  (import-linter + guard tests), not conventions.
- No vendor/provider SDKs enter the tree in Milestone 0; they arrive later behind
  adapters and remain `UNVERIFIED` until rights are confirmed (GAP-004..007, 019).
- Under D-6, any vendor-required alternate runtime is isolated behind an
  adapter/process boundary and never alters canonical contracts
  (`SIXEYES-CONTRACTS-CORE-001`).

## Non-execution boundary

No decision here introduces order routing or automated execution. The system has no
order-routing capability, consistent with `PROJECT_CONSTITUTION §2`.
