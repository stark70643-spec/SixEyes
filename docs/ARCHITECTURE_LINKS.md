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

