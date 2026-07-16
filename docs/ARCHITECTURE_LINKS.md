# Architecture Links — Source ↔ Frozen Document IDs

Per `SIXEYES-ARCH-REPO-001 §9`: runtime source may reference architecture document
IDs but must not embed large copied architecture prose. This file is the mapping.
It is validated by `tools/docs_validation` (a document ID referenced by source must
exist in the frozen architecture).

## Foundation (Milestone 0)

| Source area | Governs / conforms to | Frozen document ID |
|---|---|---|
| repo layout, `backend/app/**` layers | Repository topology & dependency direction | `SIXEYES-ARCH-REPO-001` |
| dependency-direction tests | Dependency rules (canonical owner) | `SIXEYES-ARCH-REPO-001 §5` |
| service ownership boundaries | Service boundaries | `SIXEYES-SERVICE-BOUNDARIES-001` |
| `app/core/config*` (later phases) | Configuration & DI | `SIXEYES-CONFIG-DI-001` |
| `app/core/events*`, `schemas/` | Event topology & envelope | `SIXEYES-EVENT-TOPOLOGY-001` |
| `app/schemas/**` | Core typed contracts | `SIXEYES-CONTRACTS-CORE-001` |
| Alembic migrations | Database architecture | `SIXEYES-DATA-DB-001` |
| CI / observability wiring | Observability & operations | `SIXEYES-OBSERVABILITY-001` |
| deployment assumptions | Deployment architecture | `SIXEYES-DEPLOYMENT-ARCH-001` |
| plugin/kernel skeleton | Kernel & plugin runtime | `SIXEYES-ARCH-KERNEL-001` |

## Note on `DEPENDENCY_RULES.md`

The frozen file `02_ARCHITECTURE/DEPENDENCY_RULES.md` is a scaffold-level summary
and carries **no document ID of its own**. The canonical, ID-bearing owner of the
dependency-direction rules is `SIXEYES-ARCH-REPO-001 §5` (Repository Topology,
"Dependency rules"). This table therefore cites `SIXEYES-ARCH-REPO-001 §5`; no ID
was invented for the ID-less summary file.

## Authority

Top authority is the Frozen RC1 architecture and
`00_MASTER/FINAL_RELEASE/FINAL_FREEZE_CERTIFICATE.md`
(`SIXEYES-V3-FREEZE-RC1`). This mapping records conformance; it never overrides the
architecture. Later milestones extend this table as their modules are built.

## Test-taxonomy divergence (A-7)

**This is documentation repair, not a new architecture ruling.** The divergence below was
already accepted and shipped in Phase 0.4 C4 (`63844cf`); the guard test asserts it is
recorded here, and it was not. This section makes that accepted statement true. No test,
marker, directory name, or test behaviour is changed by adding it.

Two test taxonomies exist, and they deliberately differ:

| | Categories |
|---|---|
| **Backend implementation** — `backend/app/tests/` | `unit` · `integration` · `contract` · `architecture` |
| **Frozen RC1** — `17_TESTS_CERTIFICATION/` | `unit` · `integration` · `security` · `performance` · `replay` · `chaos` |

**Why they differ.** The frozen tree is a *certification* taxonomy: it groups tests by the
qualities a release must be certified against. The backend tree is an *execution* taxonomy:
its four categories are pytest **markers**, and the markers are what the quality gates select
on. `contract` and `architecture` are local execution categories with no frozen counterpart —
the frozen tree stores its contract tests physically inside `unit/` (e.g.
`17_TESTS_CERTIFICATION/unit/test_core_contracts.py`), which is fine for certification but
useless for a gate that needs to select them.

**Which source is authoritative for which purpose.**

- `backend/pyproject.toml` `[tool.pytest.ini_options] markers` is authoritative for **what
  the gates run**. `--strict-markers` is on, so an unregistered marker is a hard error.
- The frozen `17_TESTS_CERTIFICATION/` taxonomy remains authoritative for **what must
  eventually be certified**. `CLAUDE_BUILD_HANDOFF`'s deliverable standard still requires
  security and replay tests from the milestones that own those behaviours; the absence of
  `security/`, `performance/`, `replay/` and `chaos/` directories in `backend/app/tests/`
  today reflects that Milestone 0 owns none of them — **not** that they have been dropped.

**Guarded against silent drift.** `backend/app/tests/architecture/test_test_taxonomy.py`
asserts the registered markers, the directories on disk, and the markers actually applied all
agree, and fails if a test module in a category directory carries no matching marker. An
unmarked module would otherwise be selected by no gate and never run — green, and invisible.

## Phase 0.3 — Migration and persistence tooling

| Module / file | Governing document |
|---|---|
| `backend/alembic.ini` | `SIXEYES-DATA-DB-001 §11`; `SIXEYES-CONFIG-DI-001` (no credentials; URL via secret reference) |
| `backend/migrations/env.py` | `SIXEYES-DATA-DB-001 §11`; `SIXEYES-CONFIG-DI-001` (typed config, fail closed, no service locator) |
| `backend/migrations/script.py.mako` | `SIXEYES-DATA-DB-001 §6, §7, §11` |
| `backend/migrations/versions/0001_baseline.py` | `SIXEYES-ARCH-REPO-001 §11` (build order: no domain tables in M0) |
| `app/infrastructure/database/protected_tables.py` | `SIXEYES-DATA-DB-001 §4` (table names), `§8` (append-only), `§11` (audit protection) |
| `app/infrastructure/database/migration_guard.py` | `SIXEYES-DATA-DB-001 §11` — runtime enforcement |
| `app/infrastructure/database/migration_policy.py` | `SIXEYES-DATA-DB-001 §6, §7, §11` — static enforcement |
| `app/infrastructure/database/column_policy.py` | `SIXEYES-DATA-DB-001 §5, §6, §7` |
| `app/infrastructure/database/naming.py` | `SIXEYES-DATA-DB-001 §5` (deterministic constraint names) |
| `app/infrastructure/secrets/resolver.py` | `SIXEYES-CONFIG-DI-001` (references resolved at point of use; fail closed) |
| `tools/migration_check.py` | `SIXEYES-DATA-DB-001 §11` — executable pre-merge gate |
| `docs/MIGRATION_POLICY.md` | `SIXEYES-DATA-DB-001 §5–§8, §11–§12` |

## Phase 0.5 — CI pipeline and validation tooling

The frozen GAP-001 record remains unchanged. Phase 0.5 records implementation evidence
and current disposition in the live verification layer
(`docs/verification/PHASE_0_5_VERIFICATION.md`).

Each row names the exact frozen source that governs it. Where the authority is general
rather than a specific frozen mandate for the component, the row is labeled an
**implementation mapping** — recorded conformance, not an invented frozen requirement.

| Module / file | Governing authority (exact source) | Nature |
|---|---|---|
| `.github/workflows/ci.yml` | `18_IMPLEMENTATION/IMPLEMENTATION_STAGE_INDEX.md` Stage 01 — "Repository, CI, linting, type checking, dependency locks, documentation validation"; platform choice DECISION D-4 (BUILD_LOG); CI/observability wiring row in the Foundation table above cites `SIXEYES-OBSERVABILITY-001` (`20_DEPLOYMENT_OPERATIONS/OBSERVABILITY/OBSERVABILITY_AND_OPERATIONS.md`) | Frozen Stage-01 mandate (CI); observability link inherited from the Foundation table |
| `tools/docs_validation.py` | `SIXEYES-ARCH-REPO-001 §9` (`02_ARCHITECTURE/REPOSITORY_TOPOLOGY.md`) — source may reference document IDs, must not copy prose; a referenced ID must exist in frozen authority. Also Stage 01 "documentation validation" (same index row) | Frozen mandate |
| `tools/secret_scan.py` | CLAUDE.md repository-safety rules ("Never commit secrets"; never read `.env` values) and the secret-reference-only configuration policy of `SIXEYES-CONFIG-DI-001` (`14_DATA_BACKEND/SERVICES/CONFIGURATION_AND_DEPENDENCY_INJECTION.md`). No frozen document mandates a scanner specifically | **Implementation mapping** — general authority, honestly labeled; not a frozen mandate |

