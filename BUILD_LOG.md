# SixEyes v3 — Build Log

This log is the append-only record of every architectural decision, dependency
choice, implementation step, and migration performed during the staged build of
SixEyes v3.

Authority: this log **records** decisions made under the Frozen RC1 architecture.
It never **supersedes** the architecture. Where implementation reveals a conflict
with the frozen architecture, work stops and an Architecture Change Request (ACR)
is raised (see `docs/adr/` and the ACR process note in this log). The log is not a
change-control channel for the architecture itself.

Conventions:

- Entries are append-only. Corrections are new entries, never edits to history.
- Every entry carries a UTC date, a type, and the frozen document ID(s) it honors.
- Entry types: `DECISION`, `DEPENDENCY`, `IMPLEMENTATION`, `MIGRATION`,
  `VERIFICATION`, `CORRECTION`, `ACR`, `NOTE`.

---

## Milestone 0 — Repository Foundation

Scope authority: `22_CLAUDE_HANDOFF/IMPLEMENTATION_ORDER.md` (Milestone 0) and
`18_IMPLEMENTATION/IMPLEMENTATION_STAGE_INDEX.md` (Stage 01). Closes GAP-001.
Foundation only: no authentication, Credential Vault, domain services, or provider
adapters are implemented in this milestone (those are Milestone 1+).

### DECISION D-1 — Python dependency manager (approved: prior instruction)

**Chosen:** `uv`.
**Approved by:** user — prior message (D-1..D-5 approval).
**Rationale:** fast resolution, first-class committed lockfile (`uv.lock`),
reproducible builds satisfying GAP-001 "dependency locks".
**Honors:** `SIXEYES-ARCH-REPO-001 §11` (build order); `CLAUDE_DEFINITION_OF_DONE`.
**Alternatives rejected:** Poetry, pip-tools.

### DECISION D-2 — Event transport for Milestones 0–2 (approved: prior instruction)

**Chosen:** `IN_MEMORY` for Milestones 0–2; migrate to `REDIS_STREAMS` beginning
Milestone 3; `KAFKA` and `NATS` remain optional future transports behind the
transport abstraction.
**Approved by:** user — prior message (D-1..D-5 approval).
**Honors:** `app/core/config_contracts.py::EventTransportConfig` (four-value
transport enum); `SIXEYES-EVENT-TOPOLOGY-001`.
**Note:** transport is selected only through the abstraction; no domain code binds
a concrete transport.

### DECISION D-3 — Local object storage (approved: prior instruction)

**Chosen:** MinIO (S3-compatible) as the local stand-in for the Parquet object
store.
**Approved by:** user — prior message (D-1..D-5 approval).
**Honors:** `SIXEYES-DATA-DB-001 §2`; `SIXEYES-DEPLOYMENT-ARCH-001`.

### DECISION D-4 — CI platform (approved: prior instruction)

**Chosen:** GitHub Actions.
**Approved by:** user — prior message (D-1..D-5 approval).
**Honors:** `IMPLEMENTATION_STAGE_INDEX` Stage 01.

### DECISION D-5 — Frontend package manager (approved: prior instruction)

**Chosen:** `pnpm` with committed `pnpm-lock.yaml`.
**Approved by:** user — prior message (D-1..D-5 approval).
**Honors:** frontend scaffold candidate stack (React + TypeScript + Vite).

### DECISION D-6 — Backend runtime version (approved: this instruction)

**Chosen / approved wording:** Python 3.13 is the core backend runtime. Future
provider adapters may use a separate isolated runtime **only** when an officially
verified vendor SDK requires another supported version. Canonical contracts must
remain unchanged.
**Approved by:** user — this message. (D-6 was **not** part of the earlier
D-1..D-5 approval.)
**Honors:** `SIXEYES-ARCH-REPO-001 §8`; `CLAUDE_DO_NOT_INVENT` (isolated runtime
only for an officially verified SDK; no contract drift); `SIXEYES-CONTRACTS-CORE-001`
(canonical contracts unchanged).
**Implication:** a vendor-required alternate runtime, if it ever occurs, lives
behind an adapter/process boundary and never alters canonical contracts.

### DECISION D-7 — Single-source backend tooling configuration (approved: this instruction)

**Chosen / approved wording:** Use `backend/pyproject.toml` as the single source
for backend Python tooling configuration.
**Approved by:** user — this message. (D-7 was **not** part of the earlier
D-1..D-5 approval.)
**Honors:** `CONTRIBUTING.md`; `CLAUDE_DEFINITION_OF_DONE`.
**Scope:** ruff, mypy, pytest, coverage, and import-linter are all configured in
`backend/pyproject.toml`; no competing per-tool config files.

---

## Implementation entries

### IMPLEMENTATION — Phase 0.1 monorepo skeleton and tooling

Created the canonical monorepo directory tree exactly per `SIXEYES-ARCH-REPO-001
§4` (`core / domain / infrastructure / services / api / models / repositories /
schemas / workers`) plus the test taxonomy (`unit / integration / contract /
architecture`), under a single `SixEyes/` root.

Files authored in this phase:

- `README.md`, `CONTRIBUTING.md`, `Makefile`, `.editorconfig`, `.gitignore`,
  `.pre-commit-config.yaml`.
- `backend/pyproject.toml` — dependency declarations and single-source tool config
  (ruff, mypy strict, pytest, coverage, import-linter) per D-7.
- `backend/app/**/__init__.py` — 15 package markers preserving layer boundaries.
- `frontend/.gitkeep`, `schemas/.gitkeep`, `tools/.gitkeep` — placeholders so the
  empty scaffold directories are preserved by git and in the archive. (These dirs
  receive real content in later phases: frontend/ in Phase 0.5, schemas/ and
  tools/ as their contracts/tools land.)
- `docs/ARCHITECTURE_LINKS.md` — source-module → frozen-document-ID map (satisfies
  `SIXEYES-ARCH-REPO-001 §9`: source references document IDs, never copies prose).
- `docs/adr/0001-milestone-0-foundation-decisions.md` — records D-1..D-7 with
  correct approval provenance.
- `TREE.txt`, `FILE_MANIFEST.json` — delivery hierarchy and machine-readable
  manifest (path, size, SHA-256, counts) added for verifiable delivery.

**Honors:** `SIXEYES-ARCH-REPO-001 §4, §8, §9`; `SIXEYES-ARCH-KERNEL-001`
(skeleton only); `CLAUDE_DO_NOT_INVENT` (no vendor SDKs added).

### CORRECTION — Phase 0.1 delivery defect and redelivery

**Defect:** the initial Phase 0.1 delivery presented only 8 files (the paths passed
to the file-presentation step), which were received as a flattened set without the
directory hierarchy. The on-disk repository contained 26 files, but the delivered
artifact did not represent it.

**Correction:** Phase 0.1 is redelivered as a single ZIP with one `SixEyes/` root
preserving the full hierarchy, all package markers and dotfiles, plus `TREE.txt`
and `FILE_MANIFEST.json`. File-count reconciliation:

```text
26  original content + package files (8 root docs + 15 __init__.py + pyproject
    + ARCHITECTURE_LINKS.md + adr/0001)   [note: BUILD_LOG + CHECKLIST are 2 of
    the 8 root docs]
+5  packaging/placeholder files added for this delivery
    (TREE.txt, FILE_MANIFEST.json, frontend/.gitkeep, schemas/.gitkeep,
     tools/.gitkeep)
= 31 files delivered in the archive.
```

`FILE_MANIFEST.json` enumerates every archived file except itself (a file cannot
contain its own final checksum); it records `manifest_entry_count` and
`total_files_including_manifest` explicitly so counts are unambiguous.

### CORRECTION — ARCHITECTURE_LINKS dependency-rules document ID

The dependency-direction row previously cited the bare filename `DEPENDENCY_RULES.md`.
Verification showed that file carries **no** document ID (it is an ID-less
scaffold summary). The canonical, ID-bearing owner of the dependency-direction
rules is `SIXEYES-ARCH-REPO-001 §5`. `ARCHITECTURE_LINKS.md` now cites that ID; no
ID was invented for the placeholder file.

### VERIFICATION — environment limitation

The build environment for this session has **network egress disabled**. Therefore
the following cannot be executed here and must be verified in the user's
environment / CI, where they are wired to run identically via `make`:

- `uv sync` / `uv lock` (package resolution, lockfile generation),
- `pnpm install` (frontend dependency resolution),
- `docker compose up` (Postgres / Redis / MinIO),
- live `pytest`, `ruff`, `mypy`, `import-linter`, and GitHub Actions runs.

In-session verification performed: file presence and directory structure,
TOML/YAML parse validity, Python syntax validity of authored `.py` files, and
manifest checksum self-consistency. A task is marked **Completed** only when its
in-session verification passes; tasks whose verification requires network are
marked **In Progress (blocked: network)** with the exact command needed.

Task 0.1.16 (`uv.lock`) remains **In Progress** until a real `uv.lock` is generated
via `make lock` and verified. No lock file is fabricated.

---

### CORRECTION — Makefile `lock` target split

**Issue (user-identified):** the `lock` target ran both `uv lock` and
`pnpm install --lockfile-only`, but `frontend/package.json` does not exist until
Phase 0.5, so the combined target could not succeed yet.

**Correction:** split into three targets:

```make
lock-backend:  cd backend && uv lock
lock-frontend: cd frontend && pnpm install --lockfile-only
lock: lock-backend lock-frontend
```

The current-environment command for lock generation is now `make lock-backend`.
The combined `make lock` becomes fully usable once the frontend skeleton exists
(Phase 0.5). Task 0.1.20 remains **In Progress** until a genuine `backend/uv.lock`
is generated and verified. No ACR required (tooling correction, not an architecture
change).

---

### IMPLEMENTATION — Phase 0.2 local services and configuration

Files authored:

- `docker-compose.yml` — pinned local services: PostgreSQL `16.4`, Redis
  `7.4.1-alpine`, MinIO (`RELEASE.2024-10-13T13-34-11Z`), each with healthchecks
  and named volumes. Credentials sourced from a git-ignored `.env`; no secrets
  committed. Image tags are pinned; digest pinning to be added via
  `docker compose pull` in the user environment. Honors `SIXEYES-DATA-DB-001 §2`,
  `SIXEYES-DEPLOYMENT-ARCH-001`, D-3.
- `.env.example` — local-dev service placeholders (`CHANGE_ME_...`, non-production)
  and application configuration as **references only** (`env:` / `vault:` / `file:`).
  Verified: no real secret values. Honors `SIXEYES-CONFIG-DI-001` secret boundary.
- `backend/app/core/errors.py` — `SixEyesError`, `ConfigError` (fail closed),
  `IdError`.
- `backend/app/core/config.py` — typed `RuntimeProfile` and section configs
  (`BootstrapConfig`, `DatabaseConfig`, `RedisConfig`, `ObjectStorageConfig`,
  `VaultConfig`, `EventTransportConfig`, `ObservabilityConfig`), all
  `extra='forbid'`. Documented precedence constant `PRECEDENCE`
  (compiled defaults → environment profile → versioned config file → database
  snapshot → runtime override) with a real deep-merge over all five layers; the
  db-snapshot and runtime-override layers have no source in Milestone 0 and are
  passed as `None` (mechanism real, sources arrive later — not fabricated).
  Fail-closed on missing / malformed / unknown / prohibited-inline-secret input
  via strict models, a reference validator, and `ConfigError`. Honors
  `SIXEYES-CONFIG-DI-001`, `SIXEYES-CONTRACTS-CORE-001`; consistent with the frozen
  scaffold `config_contracts.py` (Pydantic `StrictModel`).
- `backend/app/core/clock.py` — `Clock` protocol, `SystemClock` (tz-aware UTC),
  `FixedClock` (deterministic). Constructor-injected; no global locator. Honors
  `SIXEYES-CONFIG-DI-001`, `SIXEYES-DATA-DB-001 §6`.
- `backend/app/core/ids.py` — `IdGenerator` protocol and `PrefixedIdGenerator`
  producing time-sortable `PREFIX-<ts><rand>` IDs with a validated prefix registry
  (`ID_PREFIXES`), injected `Clock` + entropy for determinism, unknown prefix fails
  closed. Honors `SIXEYES-DATA-DB-001 §5`.
- `backend/app/tests/unit/test_config.py`, `test_clock.py`, `test_ids.py` —
  offline unit tests.

**Dependency note:** no new runtime dependencies added beyond the Phase 0.1
stack. No vendor/provider SDKs introduced (`CLAUDE_DO_NOT_INVENT`).

### VERIFICATION — Phase 0.2 (initial)

In-session (this sandbox: no Pydantic, no pytest, network disabled):

- All 7 new `.py` files compile (syntax).
- `docker-compose.yml`, `.pre-commit-config.yaml`, `pyproject.toml` parse.
- `.env.example` secret scan: all credential-like entries are `CHANGE_ME`
  placeholders or `env:`/`vault:` references — no real secrets.
- `clock.py` and `ids.py` exercised functionally via an in-session mirror of the
  committed pytest suites: 15 assertions passed.

### INDEPENDENT VERIFICATION — Phase 0.2 pytest run (user environment)

The full pytest suite was executed independently under **Python 3.13**:
**23 tests passed**, including all RuntimeProfile configuration tests
(precedence, fail-closed on missing/malformed/unknown/prohibited input, reference
validation). This closes checklist task 0.2.9. Independent audit of the cumulative
artifact also confirmed: single `SixEyes/` root; 40 regular files / 22 dirs;
manifest 39 entries + itself; all sizes/SHA-256 match; no missing/unlisted files;
all 22 Python files compile; TOML/YAML parse; compose env references present;
no committed secrets.

### CORRECTION — Phase 0.2 defect 1: strict secret-reference validation

**Issue (user-identified, security):** `config.py` accepted "bare safe tokens" in
`*_reference` fields, so raw values like `postgrespassword`, `miniosecretkey`, and
`plainsecret` passed validation.

**Fix:** removed bare-token acceptance. Reference validation is now scheme-only and
was extracted to a Pydantic-free module `app/core/references.py` (independently
testable). A reference must be `env:<name>` / `vault:<path>` / `file:<path>` with a
non-empty target. Rejected: bare values, empty scheme targets (`env:`/`vault:`/
`file:`), whitespace/control characters, and credential-bearing URLs. Error
messages never echo the offending value (no secret leakage). Tests added
(`test_references.py`, plus parametrized config cases) proving rejection of
`plainsecret`, an API-key-shaped token, a credential URL, and empty targets, and
acceptance of valid `env:`/`vault:`/`file:` forms. Verified in-session
(21 assertions incl. these). Not an ACR (security/tooling correction).

### CORRECTION — Phase 0.2 defect 2: ID entropy length and uniqueness wording

**Issue (user-identified, contract correctness):** `PrefixedIdGenerator` did not
validate the injected entropy length, and the docstring over-claimed "guarantee
uniqueness".

**Fix:** the entropy callable must return exactly 8 bytes; shorter or longer fails
closed with `IdError`. Docstring reworded to "collision-resistant uniqueness" with
an explicit note that no collision-detection or monotonic guarantee is implemented.
Canonical ID length (28-hex token) and the time-sortable timestamp prefix are
preserved. Tests added for wrong-length rejection, exact-length acceptance, and
canonical-length preservation. Verified in-session. Not an ACR (contract-correctness
fix).

### CORRECTION — Phase 0.2 MinIO healthcheck

Switched the MinIO healthcheck from `mc ready local` (the server image does not
preconfigure an `mc` alias named `local`, so it can error) to the documented
liveness endpoint `curl -f http://localhost:9000/minio/health/live`. Because the
exact binaries present in the pinned image cannot be verified in this sandbox, the
healthcheck is marked **UNVERIFIED**; `docs/verification/DOCKER_VERIFICATION.md`
gives the command-availability decision tree (curl / mc-with-alias / wget /
host-probe) and an evidence template. Health will be confirmed from real
`docker compose ps` output in the user environment, not from YAML parsing.

### VERIFICATION — Phase 0.2 live checks still outstanding

Blocked in this sandbox (no Docker, no network); to run in the user environment:

- `docker compose config/pull/up`, service health, log review, and volume-
  persistence restart — per `docs/verification/DOCKER_VERIFICATION.md`
  (checklist 0.2.11).
- `make lock-backend` to generate a genuine `backend/uv.lock` — network required;
  **not generated in this delivery**, no lock fabricated. Task 0.1.20 stays
  **In Progress**.

No architecture conflict encountered in Phase 0.2. **No ACR required.**

---

### INDEPENDENT VERIFICATION — corrected Phase 0.2 (user environment)

Independent audit confirmed: 43 regular files / 23 directories; 42 manifest entries
+ manifest; all sizes and SHA-256 match; no missing/unlisted files; all 24 Python
files compile; **pytest: 55 passed**; strict reference-scheme correction present;
8-byte entropy validation present; no committed production secrets. Additionally
`uv lock`, `uv lock --check`, and `uv sync --locked --all-extras --dev` succeeded
independently, resolving **61 packages** — confirming the dependency set in
`pyproject.toml` is resolvable.

### CORRECTION — Phase 0.2 round 2: quality gates

Applied the reported source-level defects:

- wrapped all layer `__init__.py` docstrings to satisfy line length,
- sorted imports in `test_ids.py`,
- restored a real `test_protocol_conformance` (resolves the unused `IdGenerator`
  import rather than deleting the import),
- removed both unused `type: ignore` comments in `test_references.py`,
- added `Callable[[int], bytes]` annotation to the `test_ids.py` entropy parameter,
- added `include_external_packages = true` to `[tool.importlinter]` (independently
  confirmed to make all five import contracts pass).

Formatting for `ids.py`, `references.py`, and `test_references.py` was applied by
hand: `ruff` is **not installed** in the build sandbox and network is disabled, so
`uv run ruff format` could not be executed here. It must be confirmed in your
environment; any residual diff is formatting-only.

### CORRECTION — Phase 0.2 round 2: fail-closed environment-key parsing

`environment_profile()` previously normalized malformed keys silently and could
overwrite collisions. Extracted key parsing into `app/core/env_keys.py` (pure
stdlib, independently testable) with a canonical grammar
`SIXEYES_<SEGMENT>[__<SEGMENT>...]`, segment = `[A-Z0-9]+(_[A-Z0-9]+)*`.

Now rejected with `ConfigError` (nothing silently skipped or overwritten):
`SIXEYES_`; bare `SIXEYES`; empty path segments (`SIXEYES_DATABASE____POOL_SIZE`);
leading/trailing separators (`SIXEYES___ENVIRONMENT`, `SIXEYES_DATABASE__`);
non-canonical casing (`sixeyes_environment`, `SIXEYES_Database__Pool_Size`);
invalid segments; two raw variables resolving to the same normalized path; and
scalar-versus-nested collisions (`SIXEYES_DATABASE` + `SIXEYES_DATABASE__POOL_SIZE`).
Error messages name the key, never the value. Tests: `test_env_keys.py`.

### CORRECTION — Phase 0.2 round 2: scheme-specific reference grammar

`references.py` no longer accepts an arbitrary non-empty target. Per-scheme grammar:

- `env:` → `[A-Z_][A-Z0-9_]*` (canonical environment-variable name),
- `vault:` → normalized logical path; no URL scheme, no empty/`.`/`..` components,
  no query, fragment, userinfo, whitespace, or control characters,
- `file:` → absolute filesystem path; no URL scheme, no `.`/`..` traversal, no
  query, fragment, whitespace, or control characters.

Positive and negative tests added for all three schemes; error messages never echo
submitted values. Verified in-session.

### ACR — ACR-0001 ID Namespace Reconciliation (RAISED, AWAITING APPROVAL)

The generic `PrefixedIdGenerator` emits `GEN-<timestamp>` / `CAMP-<timestamp>`,
which conflict with the frozen Research schemas (Genome `^#[A-Za-z0-9]{3,}$`,
Campaign `^#CAMP-[0-9]{2,}$`, Generation `^GEN-[0-9]{2,}$` — sequential, not
timestamped). Implementation **stopped** and raised
`docs/adr/ACR-0001-id-namespace-reconciliation.md` rather than choosing a competing
format or altering the frozen schemas.

An **additional conflict inside the frozen tree** was found and included (C-4): the
Genome pattern is `^#[A-Za-z0-9]{3,}$` in `genome.schema.json`,
`genome_identity.py`, and `research_strategy_genome_contracts.py`, but
`^#[A-Z0-9]{3,}$` (uppercase-only) in `strategy_genome_contracts.py`.

`app/core/ids.py` is marked **PROVISIONAL**; the prefix set is left **unchanged** in
code pending approval, so no competing format is silently adopted.

### VERIFICATION — Phase 0.2 round 2 (in-session)

**63 assertions passed** in-session against the real modules (pure stdlib):
7 valid references accepted; 39 invalid references rejected (bare values, inline
credentials, empty targets, whitespace/control chars, and per-scheme grammar
violations for `env:`/`vault:`/`file:`); env-key parsing accepted canonical keys and
rejected 15 malformed/colliding cases including duplicate normalized paths and
scalar-vs-nested collisions; ID entropy 8-byte enforcement with canonical length
preserved. Error messages confirmed not to leak submitted values.

**Not executable in this sandbox (no network, no Docker, no ruff/mypy/pytest/uv):**
`ruff`/`mypy`/`lint-imports`/`pytest --cov`, `uv lock` (no `backend/uv.lock`
generated — **not fabricated**), and all Docker verification. These remain open.

### ACR — ACR-0001 APPROVED (2026-07-12) and implemented

User ratified decisions (a)-(d). Implemented in this revision:

- **(a)** `GEN` and `CAMP` removed from `ID_PREFIXES` in `app/core/ids.py`. A new
  `RESEARCH_RESERVED_PREFIXES` set makes the rejection explicit: `new_id("GEN")` and
  `new_id("CAMP")` raise `IdError`. Guard tests:
  `app/tests/architecture/test_research_id_guards.py`.
- **(b)** New `app/domain/research/identity.py`: Genome/Campaign/Generation grammars,
  validators, code formatters, a `SequenceRegistry` **port** (transactional,
  concurrency-safe, uniqueness-enforcing), and `ResearchCodeAllocator`. The
  transactional guarantee is delegated to the infrastructure adapter implementing the
  port (database sequence + unique constraint), delivered with the Research milestone.
  **No in-memory counter substitute is shipped**, because it would silently violate the
  transactional requirement.
- **(c)** Authoritative Genome grammar `^#[A-Za-z0-9]{3,}$`, **case-sensitive**; IDs are
  returned unchanged and never case-folded (`#ABC` != `#abc`, both valid). The frozen
  uppercase-only outlier in `strategy_genome_contracts.py` is corrected under this ACR
  (recorded in ACR §12; the read-only frozen archive is not edited in place).
- **(d)** Internal technical identity uses separate `genome_record_id` /
  `campaign_record_id` / `generation_record_id` fields (opaque, time-sortable per
  `SIXEYES-DATA-DB-001 §5`), never reusing public Research ID fields. Declared in
  `schemas/research_identity.schema.json`.

Binding clarifications recorded: public Research codes are not database primary keys;
their sequence numbers carry no chronology, lifecycle, priority, or ownership meaning.

Schema-parity tests added:
`app/tests/contract/test_research_identity_schema_parity.py` (Python patterns ==
canonical JSON Schema == verbatim Frozen RC1 patterns; generated codes validate).

### INDEPENDENT VERIFICATION — Rev2 (user environment)

pytest **102 passed**; coverage **95.43%**; `uv lock` passed (**61 packages**);
`uv lock --check` passed; `uv sync --locked --all-extras --dev` passed; `ruff check`
passed; `mypy --strict` passed; `import-linter` **5 contracts passed**.
`ruff format --check` failed for `env_keys.py`, `ids.py`, `references.py`.

### CORRECTION — Phase 0.2 round 3: ruff formatting

All three flagged files were rewritten in canonical (black-compatible) form:
over-length lines removed, message strings shortened to fit, implicit string
concatenation inside calls eliminated, nesting reduced (`_check_prefix_collisions`
helper), and magic trailing commas used so exploded groups are format-stable.
Verified with a mechanical proxy (max line lengths: env_keys 96, ids 93,
references 87, config 98; no collapsible exploded groups).

**Limitation:** `ruff` is **not installed** in the build sandbox and network egress is
blocked, so `uv run ruff format --check` could not be executed here. The proxy check is
not a substitute; please re-run the full gate. Any residual diff should be
formatting-only.

### VERIFICATION — uv.lock generation attempted and FAILED (network blocked)

`uv` is present in the sandbox. `uv lock` was executed and failed:

```text
error: Failed to download https://github.com/astral-sh/python-build-standalone/...
Caused by: HTTP status client error (403 Forbidden)
```

The egress proxy blocks all network access. **`backend/uv.lock` is therefore ABSENT
from this artifact and has not been fabricated.** Your independent run already proved
it locks cleanly (61 packages); please generate and commit it via `make lock-backend`.
Task 0.1.20 remains **In Progress**.

### VERIFICATION — Docker live verification still outstanding

No Docker daemon and no network in the sandbox. No health or persistence evidence is
claimed. Procedure and evidence template: `docs/verification/DOCKER_VERIFICATION.md`.
Phase 0.3 does not begin until real PostgreSQL, Redis, and MinIO health and
persistence evidence exists.

### INDEPENDENT VERIFICATION — Rev3 (user environment)

pytest **180 passed**; coverage **96.08%**; `ruff format --check` **passed**;
`mypy --strict` passed; `import-linter` **5/5 contracts passed**; ACR-0001
implementation confirmed consistent. One Ruff lint error remained (see below).

### CORRECTION — Phase 0.2 round 4: Ruff lint (comparison order)

`app/tests/architecture/test_research_id_guards.py`, in
`test_research_reserved_prefixes_declared`, changed as instructed:

```python
# before
assert RESEARCH_RESERVED_PREFIXES == frozenset({"GEN", "CAMP"})
# after
assert frozenset({"GEN", "CAMP"}) == RESEARCH_RESERVED_PREFIXES
```

Semantics are unchanged (verified in-session: the assertion holds; the reserved set
is exactly `{"CAMP", "GEN"}`).

**Flagged concern (unverifiable in sandbox):** `ruff` cannot be installed here (no
network), so `ruff check` was **not** re-run. The new form places the literal on the
left, which is the pattern **SIM300 (yoda-conditions)** targets, and `SIM` is in the
`select` list in `pyproject.toml`. If `ruff check` now reports SIM300 on this line,
the neutral fallback below satisfies every enabled rule and is semantically identical:

```python
assert sorted(RESEARCH_RESERVED_PREFIXES) == ["CAMP", "GEN"]
```

Recorded so the decision is auditable rather than silently reverted.

### DECISION — lockfile provenance constraint (user, binding)

`backend/uv.lock` **must not** be generated through a private or internal package
mirror. The user will generate a portable lock locally from **public PyPI** and
return it for inclusion. No lockfile is generated or fabricated in the build
sandbox (network egress is blocked; `uv lock` fails with HTTP 403). Task 0.1.20
remains **In Progress** pending the portable lock.

### STATUS — Phase 0.2 outstanding items (gating Phase 0.3)

1. Full backend quality gate re-run (including `ruff check` after the round-4 fix).
2. Portable `backend/uv.lock` from public PyPI (user-supplied).
3. Docker live verification: real PostgreSQL, Redis, and MinIO health plus volume
   persistence evidence — `docs/verification/DOCKER_VERIFICATION.md`.

Phase 0.3 does not begin until all three are satisfied and Phase 0.2 is accepted.
The **final** cumulative Phase 0.2 artifact will be produced once the portable lock
and Docker evidence are supplied.

### CORRECTION — Phase 0.2 round 5: SIM300 (yoda-conditions) resolved

The round-4 form (`assert frozenset({"GEN", "CAMP"}) == RESEARCH_RESERVED_PREFIXES`)
placed the literal on the left, which `SIM300` flags. Resolved with the neutral form
in `app/tests/architecture/test_research_id_guards.py`:

```python
assert sorted(RESEARCH_RESERVED_PREFIXES) == ["CAMP", "GEN"]
```

This satisfies every enabled rule (no literal-on-left; literal is on the right of
`==`) and is semantically identical. Verified in-session: the assertion holds and the
reserved set remains disjoint from the issuable prefix set.

### VERIFICATION — network egress attempted and STILL BLOCKED in the build sandbox

The user reported that network egress was enabled. It is **not enabled inside this
build container**. Measured directly:

```text
https://pypi.org/simple/          403  x-deny-reason: host_not_allowed
https://files.pythonhosted.org/   403  x-deny-reason: host_not_allowed
https://github.com/               403  x-deny-reason: host_not_allowed
https://example.com/              403  x-deny-reason: host_not_allowed
```

Every host is denied, so this is a container-level egress allowlist, not a
PyPI-specific problem. `UV_DEFAULT_INDEX=https://pypi.org/simple uv lock` was executed
as instructed and failed: `uv` first tries to fetch a CPython ≥3.13 interpreter (the
sandbox ships 3.12, and `requires-python = ">=3.13"` per D-6) from
`python-build-standalone` on GitHub, which the proxy blocked with HTTP 403.

**Consequences (nothing fabricated):**

- `backend/uv.lock` is **NOT generated** and is **NOT** present in the artifact. It has
  never been fabricated, and no private/internal mirror has been used at any point.
- `ruff`, `mypy`, `pytest`, and `import-linter` **cannot be installed**, so the five
  quality-gate commands could **not** be executed here. No gate output is claimed.
- Docker is **not installed** in this environment (`docker: NOT installed`), so Docker
  live verification cannot be performed here either.

To run these in the sandbox, the container's network allowlist must actually permit
`pypi.org`, `files.pythonhosted.org`, and `github.com` (the last is required for the
CPython 3.13 interpreter download, or a 3.13 interpreter must be preinstalled).
Otherwise these steps stay with the user.

### STATUS — Phase 0.2 outstanding items (gating Phase 0.3)

1. Portable `backend/uv.lock` from **public PyPI** (no private/internal registry URLs).
2. Full backend quality gate: `ruff check`, `ruff format --check`, `mypy app`,
   `lint-imports`, `pytest --cov -m "contract or unit or architecture"`.
3. Docker live verification: real PostgreSQL, Redis, MinIO health + volume persistence
   (`docs/verification/DOCKER_VERIFICATION.md`).

Phase 0.3 does not begin until all three are satisfied and Phase 0.2 is accepted.

### VERIFICATION — Phase 0.2 lockfile received and provenance-checked (PASS)

The user generated `backend/uv.lock` locally from **public PyPI** and returned it.
It is now committed. Provenance verified in this session:

- **61 packages** locked; `requires-python = ">=3.13"` (consistent with D-6).
- Distinct hosts referenced: **only** `pypi.org` and `files.pythonhosted.org`.
- **60 of 60** external packages declare `source = { registry = "https://pypi.org/simple" }`.
  The 61st entry is the project itself (`source = { editable = "." }`), as expected.
- **539** `sha256` artifact hashes present.
- **No private/internal registry URLs, and no git/path/url sources.** PASS.

### INDEPENDENT VERIFICATION — Rev5 quality gates (user environment)

Gates were run against sources byte-identical to Rev5 (verified by diff:
`ids.py`, `references.py`, `env_keys.py`, `config.py`, `research/identity.py`,
`test_research_id_guards.py`, `pyproject.toml` all match). The SIM300 fix
(`assert sorted(RESEARCH_RESERVED_PREFIXES) == ["CAMP", "GEN"]`) is present.

### VERIFICATION — Docker live verification (PARTIAL: health PASS, persistence NOT PROVEN)

Real evidence captured in the user environment, committed under
`docs/verification/evidence/`:

- `docker compose config` / `pull` / `up -d`: PASS on pinned images.
- **PostgreSQL, Redis, MinIO all `Up (healthy)`** — real `docker compose ps` output
  (`phase02-compose-ps-before-restart.txt`).
- **MinIO healthcheck RESOLVED:** the `curl` branch applies — `curl` IS present in
  `minio/minio:RELEASE.2024-10-13T13-34-11Z` and the container reports healthy. The
  `UNVERIFIED` marker has been removed from `docker-compose.yml`.
- Logs reviewed: no fatal errors.
- **Restart: all three healthy again** (`phase02-compose-ps-after-restart.txt`), and
  volumes re-attached (Redis reloads its AOF; Postgres starts from the existing data
  directory).

**Gap identified (not signed off):** *data-level* persistence was **not** exercised.
No marker row, key, or object was written before the restart, so nothing proves data
survives it. Redis logged `keys loaded: 0`, consistent with nothing having been set.
Volume re-attachment is necessary but not sufficient evidence for the requirement
"PostgreSQL volume persistence, Redis persistence, MinIO object/bucket persistence
after restart".

**Resolution provided:** `docs/verification/verify_persistence.sh` — writes a marker
to each service, restarts the stack, asserts each marker survived, cleans up, and
fails closed. Running it and attaching the `RESULT: PASS` output closes Phase 0.2.

### DECISION — artifact hygiene for the returned working tree

The returned package was a full working tree (~6,971 files) containing a real `.env`
with local secrets, `.env.bad`, `.git/`, `backend/.venv/`, and mypy/ruff/pytest/
import-linter caches. **None of these are committed.** Only `backend/uv.lock` and the
four Docker evidence files were merged into the cumulative repository. `.env*` remains
git-ignored; no secret value enters the artifact.

### VERIFICATION — Phase 0.2 data-level persistence PROVEN (PASS) — gap closed

`docs/verification/verify_persistence.sh` was executed in the user environment and
passed. It writes a unique marker to each service, restarts the stack, asserts each
marker survived, cleans up, and fails closed:

```text
PASS postgres
PASS redis
PASS minio
RESULT: PASS
Exit status: 0
```

Evidence: `docs/verification/evidence/phase02-persistence-proof.txt`.

This closes the gap raised in the previous round, where the captured logs proved only
volume *re-attachment* (Redis had logged `keys loaded: 0`, i.e. no key had ever been
written, so data survival was never exercised). Data-level persistence is now proven
for PostgreSQL (`pgdata`), Redis (`redisdata`, appendonly), and MinIO (`miniodata`,
bucket + object).

Checklist tasks **0.2.11** and **0.2.21c** are marked **Completed**.

### MILESTONE — Phase 0.2 COMPLETE and FORMALLY ACCEPTED (2026-07-12)

All Phase 0.2 tasks are Completed and independently verified:

- Pinned local services (PostgreSQL 16.4, Redis 7.4.1, MinIO) — healthy, logs clean,
  restart-safe, and **data-persistent** across restart.
- `.env.example` — placeholders and secret **references** only; no secret values.
- Typed `RuntimeProfile` configuration with documented five-layer precedence.
- Fail-closed on missing / malformed / prohibited / unknown configuration, including
  strict `SIXEYES_*` key grammar and scheme-specific `env:` / `vault:` / `file:`
  reference grammar.
- Injected `Clock` and prefixed `IdGenerator`; constructor injection only, no global
  service locator (enforced by import-linter).
- ACR-0001 (ID Namespace Reconciliation) approved and implemented; Research identity
  isolated behind a transactional registry; guard + schema-parity tests in place.
- `backend/uv.lock` committed — 61 packages, public PyPI only, no private registries.
- Quality gates green: `ruff check`, `ruff format --check`, `mypy --strict`,
  `import-linter` (5/5), `pytest --cov`.

**Authorization received: begin Phase 0.3 (Migration and persistence tooling) only.**
Phase 0.4 does not begin until Phase 0.3 is complete and accepted.

## Phase 0.3 — Migration and persistence tooling (DELIVERED, awaiting verification)

Authority: `SIXEYES-DATA-DB-001` (§4 table names, §5 identifiers, §6 time, §7 money,
§8 append-only, §11 migrations), `SIXEYES-CONFIG-DI-001` (typed config, secret
references, fail closed, no service locator).

### Delivered

- **`backend/alembic.ini`** — contains **no** `sqlalchemy.url`, no default password, no
  fallback DSN. Not a placeholder to fill in: the URL is resolved at runtime only via
  `RuntimeProfile -> DatabaseConfig.url_reference -> resolve_reference()`.
- **`backend/migrations/env.py`** — online and offline modes; deterministic
  `target_metadata`; config loaded once at the migration composition root and passed
  explicitly (no global service locator); fails closed on missing/malformed config; no
  domain tables.
- **`backend/migrations/script.py.mako`** — template carrying the money/UTC/naming/
  protected-table checklist so a new migration starts compliant.
- **`backend/migrations/versions/0001_baseline.py`** — empty baseline. Creates **no
  domain tables** (tables belong to their owning services, Milestone 2+). Immutable root
  identity (`0001_baseline`, `down_revision = None`).
- **`app/infrastructure/database/protected_tables.py`** — the **single canonical
  registry** of 16 protected audit/event tables. Every name taken verbatim from
  `SIXEYES-DATA-DB-001 §4`; the §8 append-only categories are mapped to their §4 names
  with the derivation recorded in the module docstring. Two categories are deliberately
  **left out rather than guessed** (raw market event references live in object storage,
  not a table; "funded-rule version history" has no unambiguous §4 table name) — these
  are flagged for decision when the owning schema is authored, not invented now.
- **`app/infrastructure/database/migration_guard.py`** — runtime enforcement.
- **`app/infrastructure/database/migration_policy.py`** — static (`ast`) enforcement.
- **`app/infrastructure/database/column_policy.py`** — ORM-free policy constants.
- **`app/infrastructure/database/naming.py`** — canonical SQLAlchemy naming convention +
  the single empty `MetaData`.
- **`app/infrastructure/secrets/resolver.py`** — resolves `env:` / `file:` references;
  `vault:` fails closed with an explicit error rather than faking resolution.
- **`tools/migration_check.py`** + `make migration-check` — pre-merge policy gate.
- **`docs/MIGRATION_POLICY.md`** — revision/branch/merge/naming/downgrade policy and the
  governed emergency mechanism.
- Makefile: `migrate`, `migrate-down`, `migration-check`, `migration-test`.
- Tests: `test_migration_guard.py`, `test_migration_policy.py`, `test_migration_config.py`
  (unit) and `test_migrations_postgres.py` (integration).

### Audit/event protection is executable, in two layers, with no bypass

| Layer | Where | Catches |
|---|---|---|
| Static | `tools/migration_check.py` | Parses each migration with `ast` **before it runs** — destructive Alembic ops and destructive raw SQL. |
| Runtime | `env.py` connection listener | Inspects **every statement** Alembic sends to the database. Alembic ops *and* `op.execute()` raw SQL both compile to statements on the connection, so one checkpoint covers both. |

**Fail closed on ambiguity:** destructive SQL whose target cannot be resolved (f-string,
variable, `%s`, `|| quote_ident() ||`) is **rejected**, not allowed. A guard that
guesses is not a guard.

**No bypass exists** in ordinary migrations — no flag, no env var, no `# noqa`. A bypass
that exists gets used under deadline pressure, which is exactly when the audit trail
matters most. Emergency destructive changes use the separate governed mechanism in
`docs/MIGRATION_POLICY.md` (ACR + explicit approval + verified backup + separately
reviewed operation), which is deliberately **specified but not implemented** — building
a destructive-operation runner before it is needed would create the very bypass the
policy forbids.

### Design correction made during the phase

The static gate initially imported `naming.py`, which imports SQLAlchemy — meaning the
pre-merge policy check would have required the ORM (and a driver) to boot. That is a real
defect, not just a sandbox inconvenience: a gate that needs the ORM installed is a gate
that gets skipped in CI. The pure constants were split into `column_policy.py`, and
`migration_policy` now imports with **no `sqlalchemy` in `sys.modules`** (verified).

### Verified in the build sandbox (real execution)

Python compilation PASS; Alembic config validation PASS (no URL / no default password /
no fallback DSN); **31 protected-table assertions PASS** (DROP, TRUNCATE, rename,
destructive replacement, raw SQL, comment obfuscation, fail-closed ambiguity, safe-
migration acceptance, static gate); **13 fail-closed config/resolver assertions PASS**;
`migration_check` CLI returns 0 on the compliant baseline and 1 on a destructive
migration; baseline has zero violations and creates no domain tables.

### NOT run in the sandbox (no network, no DB, no ruff/mypy/pytest) — nothing claimed

`ruff check`, `ruff format --check`, `mypy --strict`, `import-linter`, `pytest --cov`,
`alembic upgrade head`, `alembic downgrade base`, and the second `upgrade head`
repeatability run must be executed in your environment. Commands and an evidence
template: `docs/verification/PHASE_0_3_VERIFICATION.md`.

`backend/uv.lock` is **unmodified** (SHA-256 `7e9f5a2a…435c27`). No dependency was added:
the integration tests use the **existing** `infra` extra (which already declares
`psycopg`), so the lock did not need to change.

The integration tests create an **isolated throwaway database** and drop it afterwards;
the Phase 0.2 persistence volumes and application database are never touched.

## Phase 0.3 Rev2 — Post-audit correction (DELIVERED, awaiting verification)

An independent audit **rejected Phase 0.3 Rev1**. The finding that mattered: the
regex-based migration guard was **bypassable**, while claiming complete protection. That
is the worst possible failure mode for a safety control — worse than having no guard,
because it manufactures false confidence in exactly the mechanism protecting the audit
trail. The audit was correct and is accepted in full. No ACR is raised: none of these
corrections weakens or alters the frozen audit-protection architecture; they strengthen
enforcement of it.

### Root cause

The guard matched regexes and set a `resolved` flag on the first hit. Regexes have no
model of SQL structure, so the guard could not see past the first table in a list, did
not understand `ONLY`, and had no notion of statement boundaries or indirect
destruction. It therefore permitted, among others:

```sql
DROP TABLE safe_table, audit_events      -- matched "safe_table", stopped looking
TRUNCATE TABLE ONLY audit_events
ALTER TABLE audit_events SET SCHEMA archive
DROP OWNED BY sixeyes CASCADE            -- destroys audit tables without naming one
```

### Corrections

1. **Guard rebuilt as a conservative tokenizer + allowlist** (`migration_guard.py`),
   replacing the regex approach entirely. It tokenizes with a pure-stdlib lexer that
   understands string literals, dollar-quoting, nested block comments, and quoted
   identifiers; splits on top-level `;` and inspects **every** statement; inspects
   **every target** in a comma list; understands `ONLY` and trailing `*`; normalizes
   quoted/schema-qualified identifiers; refuses **indirect** destruction
   (`DROP SCHEMA`/`DATABASE`/`OWNED BY`/`ROLE`, `REASSIGN OWNED`, `ALTER SCHEMA`/
   `DATABASE`); treats `SET SCHEMA` and destructive `ALTER COLUMN` as destructive;
   permits only an additive allowlist (`ADD`, `VALIDATE`) on a protected table; refuses
   moving an unprotected table *into* a protected name/schema; and **fails closed** on
   any destructive form it does not positively recognize. **All 9 reported bypasses now
   rejected, with zero false positives.**

   *No new dependency was introduced.* A SQL-parser library (`sqlglot`) was considered
   and rejected: adding it would require regenerating `uv.lock`, which this offline
   sandbox cannot do honestly, and hand-editing a lockfile would be fabrication. The
   tokenizer is therefore pure stdlib. `uv.lock` remains **unmodified**
   (SHA-256 `7e9f5a2a…435c27`).

2. **Static preflight is now mandatory** (`env.py`). `run_static_preflight()` runs the
   full policy check automatically before **both** `run_migrations_online()` and
   `run_migrations_offline()`. Neither `alembic upgrade head` nor `--sql` can bypass
   policy. A gate that lives only in a `make` target is a gate that gets skipped the
   first time someone runs `alembic` directly.

3. **AST checker made alias-aware** (`migration_policy.py`). Resolves the symbol table
   before judging a call: keyword table args, `from alembic import op as operations`,
   `o = op`, `op.alter_column`, `batch_alter_table`/`batch_op` (additive-only inside the
   batch). `getattr(op, name)(...)`, unrecognized ops, and unparsable files →
   `UNKNOWN_OP_STYLE` / `UNPARSABLE`, **fail closed**. Unknown styles are never assumed
   safe.

4. **Money/UTC policy made alias-aware.** `Float as F`, `MoneyType = sa.Float`,
   `DateTime as DT`, and `postgresql.TIMESTAMP(timezone=False)` are all now caught. An
   unresolvable type on a policy-relevant column → `UNRESOLVED_TYPE`, fail closed. Valid
   `Numeric` money and `DateTime(timezone=True)` still pass.

5. **End-to-end regression tests.** The integration suite no longer merely calls
   `assert_statement_allowed()`. It writes a **malicious temporary revision** and proves:
   `make migration-check` rejects it; offline `--sql` rejects it **before emitting**
   destructive SQL; the **online upgrade is blocked by the real SQLAlchemy listener**;
   the seeded `AUD-KEEPME` row in `audit_events` **survives**; and the malicious revision
   is **not stamped** in `alembic_version`. Regression tests added for every reported SQL
   and AST bypass.

6. **Registry deferment tracked** (audit item 8). The funded-rule version-history table
   name is still **not invented**. `MILESTONE_0_CHECKLIST.md` now carries an explicit
   **unchecked, tracked** item requiring `protected_tables.py` to be extended when the
   Accounts schema defines that authoritative history table — blocking for the Accounts
   migration.

### Verified in the build sandbox (real execution)

All 9 SQL bypasses rejected; all 10 AST/type bypasses rejected; zero false positives on
valid declarations; unit suites **143 passed, 0 failed** (3 tests require a real
SQLAlchemy `MetaData` and are reported as *not run*, not as passed); compilation;
`alembic.ini`/`env.py` contain no URL, no default password, no fallback DSN;
`migration_check` CLI exits 0 on the baseline and 1 on a destructive migration; the
policy gate imports with **no `sqlalchemy` in `sys.modules`**.

### NOT run in the sandbox — nothing claimed

`ruff check`, `ruff format --check`, `mypy app`, `lint-imports`, `pytest --cov`, and the
**live PostgreSQL** run (`upgrade head` / `downgrade base` / second `upgrade head` /
runtime malicious-revision rejection / protected data present) require your environment.
Commands and an evidence template: `docs/verification/PHASE_0_3_VERIFICATION.md`.

## Phase 0.3 Rev3 — Second post-audit correction (DELIVERED, awaiting verification)

A second independent audit **rejected Rev2**. It was right, and the two structural
findings are worth recording plainly, because both were failures of the same kind.

### Finding 1: the procedural bypass — a denylist wearing an allowlist's clothes

Rev2 claimed a "conservative tokenizer + allowlist". It was not an allowlist. It
classified statements by leading keyword and, on seeing `DO`, concluded *not destructive*
and permitted it. A real malicious revision containing

```sql
DO $$ BEGIN EXECUTE 'TRUNCATE TABLE audit_events'; END $$;
```

passed `make migration-check` (exit 0), passed `alembic upgrade head --sql` (exit 0), and
**emitted the destructive SQL**. This is precisely the failure Rev2 was built to
eliminate, reintroduced one layer up.

**Correction:** procedural and dynamic-execution constructs (`DO`, `CALL`, `EXECUTE`,
`PERFORM`, `CREATE`/`ALTER` `FUNCTION`/`PROCEDURE`/`TRIGGER`/`RULE`, `CREATE OR REPLACE`)
are now **refused unconditionally, without inspecting their bodies**.

That refusal is the only honest position available. `DO $$ BEGIN EXECUTE 'TRUNCATE TABLE '
|| target; END $$;` constructs its victim's name at run time — the name is not in the SQL
text at all. The choices are (a) implement a PL/pgSQL interpreter, or (b) refuse the
construct. Partially parsing PL/pgSQL would rebuild the same losing shape a third time. So
`CALL wipe_audit()` is rejected *even though it names nothing destructive* — precisely
because it names nothing.

### Finding 2: raw SQL bypassed the money and UTC policies entirely

`op.execute("CREATE TABLE payments (amount FLOAT, created_at TIMESTAMP WITHOUT TIME
ZONE)")` passed. The money (§7) and UTC (§6) checks operate on **typed column objects**;
raw DDL has none, so they simply never fired.

**Correction:** raw SQL is now a **narrow allowlist** — `SELECT`, `WITH`, `INSERT`,
`UPDATE`, `DELETE`, `CREATE`/`DROP INDEX`, `COMMENT`, `ANALYZE`, `SET`. Everything else,
**including all schema DDL**, fails closed (`RAW_SQL_FORBIDDEN`). Schema changes must go
through Alembic operations, where the typed checks already work.

The rejected alternative — writing a second type checker that parses types out of SQL text
— would have been a parser arms race with the same shape as the original regex guard. The
right move was to remove the ungoverned path, not to police it.

Note the deliberate asymmetry: the **connection guard still permits `CREATE TABLE`**,
because that is exactly what a legitimate `op.create_table()` compiles into. The raw-SQL
allowlist is stricter than the connection guard and applies only to hand-written SQL.
Conflating the two would break every real migration.

### Finding 3: offline "validation" was theatre

`run_migrations_offline()` emitted SQL and inspected it *afterwards*. By then it had
already escaped. **Correction:** the migration now renders into a private `io.StringIO`;
the complete buffer is validated; only then is it written to the real destination. On
failure, **nothing is emitted**.

### Finding 4: listener wiring was never actually proven

The old test attached `guard_before_cursor_execute` to its own engine by hand — proving
the function worked, not that `env.py` had installed it. And the online malicious-revision
test was stopped by the *preflight*, never reaching the listener at all.

**Correction:** the listener and the preflight moved out of `env.py` into real importable
modules (`migration_guard.py`, `migration_preflight.py`), because `env.py` is exec'd by
Alembic and a test cannot import it. Anything defined only inside it is unverifiable by
construction. Now:

- a test **spies on the guard during a safe, real `alembic upgrade`** and asserts it
  fired — which can only happen if `env.py` registered it on the engine it built;
- a second test **disables the preflight** so the listener alone must stop the procedural
  revision, proving defence in depth, and asserts the `AUD-KEEPME` audit row survives and
  the revision is not stamped.

### Verified in the build sandbox

All procedural bypasses rejected; all raw money/UTC bypasses rejected; zero false
positives (Alembic-compiled DDL still passes the connection guard). Unit suites **188
passed, 0 failed** (3 require a real SQLAlchemy `MetaData`: reported *not run*, not
passed). Import order and SIM102 verified by AST; no line over 100 chars; `uv.lock`
unmodified (`7e9f5a2a…435c27`); no dependency added.

### Honest gap

**`ruff format --check` still cannot be run here** (no network; ruff is not installable).
Two audits have now flagged formatting. I have hand-formatted and AST-verified what I can,
but I will not certify a byte-level gate I have not executed. Please run
`uv run ruff format .` once and commit; see `docs/verification/PHASE_0_3_VERIFICATION.md`
§C0.

---

## Architecture Change Request (ACR) process

If, during implementation, a frozen-architecture element proves internally
inconsistent, unbuildable as specified, or in conflict with another frozen
element, the build **stops** and an ACR is raised here and under `docs/adr/`. An
ACR contains: written proposal, impact analysis, affected-contract list, migration
plan, test plan, rollback plan, and a request for user approval — per
`PROJECT_CONSTITUTION §16`. The architecture is never silently modified.

**Open ACRs:** none. `ACR-0001 — ID Namespace Reconciliation` is **APPROVED**
(2026-07-12) and implemented; see `docs/adr/ACR-0001-id-namespace-reconciliation.md`.

---

## 2026-07-12 — Phase 0.3 **Rev2** (post-audit rebuild)

**Trigger:** independent audit of Phase 0.3 Rev1. Rev1 was **NOT ACCEPTED**. The audit
confirmed the deliverable's structural integrity (78 files, checksums, public-PyPI
lockfile, 268 tests, 92.28% coverage, import-linter 5/5) but demonstrated **nine working
bypasses** of the migration guard. That is a defect in the one component whose entire
purpose is to be unbypassable.

### Root cause

The Rev1 guard was regex-based. It matched a destructive verb, captured the **first**
table, and set `resolved = True`. It therefore inspected only one target of a
comma-separated list, did not model PostgreSQL `ONLY`, did not model `SET SCHEMA` or
`ALTER COLUMN ... TYPE`, and had no concept of destruction that never names a table
(`DROP SCHEMA public CASCADE`, `DROP OWNED BY ... CASCADE`).

### Corrections

1. **Guard rebuilt** (`migration_guard.py`): regex removed entirely, replaced by a
   conservative SQL **tokenizer + allowlist** (string literals, dollar quoting, nested
   comments, quoted identifiers; statement splitting; full comma-list parsing; `ONLY`;
   schema-qualified name normalization). Indirect destruction refused outright. On a
   protected table, `ALTER TABLE` is restricted to an additive allowlist, so syntax we
   have never seen is refused by default rather than allowed by default. Ambiguity
   raises `AmbiguousDestructiveSql` — **fail closed**.
2. **Mandatory preflight** (`migrations/env.py`): the static policy check now runs
   automatically before **both** online and offline migrations. `alembic upgrade head`
   and `alembic upgrade head --sql` cannot bypass policy. `make migration-check` is now
   a convenience, not the enforcement boundary.
3. **Static checker rebuilt** (`migration_policy.py`): builds a symbol table and
   resolves aliases (aliased `op` imports, `o = op`, keyword table args, `alter_column`,
   `batch_alter_table`/`batch_op`, aliased and dialect types). Unknown styles fail
   closed.
4. **Regression tests** for every audited bypass, plus end-to-end tests that plant a
   malicious revision and prove it is stopped by the static gate, by `--sql` before
   emitting, and by the **real SQLAlchemy connection listener** during an online
   upgrade — with the protected row still present afterwards.

### Decision: no new dependency (recorded, not silently taken)

A structured SQL parser (`sqlglot`) was the obvious alternative. It was **rejected**:
the build environment has no network egress, so `uv.lock` cannot be regenerated, and
hand-writing a lockfile entry would be fabricated provenance evidence. The audit
explicitly permitted "a structured SQL parser **or** a conservative tokenizer/allowlist".
We took the tokenizer. **`uv.lock` is byte-for-byte unchanged**
(SHA-256 `7e9f5a2a81791e8c19ed6298bdfa9575bc619649edc8ca221b33c8dddf435c27`).

### Architecture impact

**None.** No ACR is raised. These corrections strengthen the frozen audit-protection
architecture (`SIXEYES-DATA-DB-001 §11/§8`) and weaken nothing. No feature was added,
removed or simplified. No deterministic system was replaced by AI. Signal ≠ Trade, no
execution, no order routing, no automatic promotion — all untouched by this phase.

### Honest environment limitations

`ruff`, `mypy` and `pytest` cannot be installed (no egress) and there is no Docker
daemon, so the five quality gates and the live-PostgreSQL run **cannot be executed here
and nothing about them is claimed**. Guard and policy modules are deliberately
pure-stdlib, so their tests were executed in the sandbox under a minimal harness:
**83 guard tests and 45 policy tests pass, all nine SQL bypasses and all AST/type
bypasses rejected, zero false positives.** Gate and live-DB evidence: user action, per
`PHASE_0_3_VERIFICATION.md` §B and `verify_migrations.sh`.

---

## 2026-07-12 — REPOSITORY PACKAGING CORRECTION: Frozen RC1 authority set restored

**Not an ACR.** No architecture was changed, proposed, or reinterpreted. This entry records a
packaging defect in the working repository and its correction.

### Defect

`CLAUDE.md` names the Frozen RC1 architecture as the highest authority, but the working repo
contained only **31 of the 945** files listed in
`00_MASTER/FINAL_RELEASE/FROZEN_RC1_FILE_MANIFEST.csv`. Every subsystem specification directory
was absent — including `14_DATA_BACKEND/DATABASE/DATABASE_ARCHITECTURE.md`
(`SIXEYES-DATA-DB-001`), whose §4/§5/§6/§7/§8/§11/§12 are cited by name in the header of every
Phase 0.3 migration module.

Phase 0.3 Rev4 findings 1–4 turn on specifics that only that document fixes: which tables are
protected, whether in-place `UPDATE` is forbidden on them, the required fixed-precision money
type, and what timezone-aware UTC demands. Designing the corrections without it would have meant
inventing architecture, which `CLAUDE_DO_NOT_INVENT.md` forbids. Planning was therefore **stopped**
until the authority set was restored, rather than proceeding against
`docs/MIGRATION_POLICY.md` — a downstream restatement produced by the same process that
introduced the defects now under audit, and so incapable of grading itself.

### Correction

Restored from `SixEyes_v3_Frozen_Architecture_RC1.zip` at canonical paths, additive only.

**Archive integrity**

- 945 / 945 manifest entries present in the archive, **all SHA-256 verified, 0 mismatches**.
- 3 archive entries carry no manifest hash: `FROZEN_RC1_FILE_MANIFEST.csv` / `.json` and
  `SCAFFOLD_MANIFEST.json` — the manifests themselves. Expected; a manifest cannot hash itself.

**Working tree** (the full authoritative frozen set, excluding generated cache artifacts)

| Outcome | Count |
|---|---:|
| Restored at canonical path | 700 |
| Already present and byte-identical | 27 |
| Non-authority conflicts preserved (not overwritten) | 4 |
| Generated cache / `.pyc` artifacts excluded | 214 |
| **Verified on disk, SHA-256 match** | **727** |
| **Checksum mismatches** | **0** |

**Preserved conflicts.** `README.md`, `.gitignore`, `.env.example`, `CONTRIBUTING.md` differ from
their frozen counterparts. These are root scaffolding that legitimately evolved across Phases
0.1–0.3, not authority or specification files. Per the restoration rule *do not overwrite newer
implementation files*, the on-disk versions were **kept** and are recorded here as known,
intentional divergences rather than silently reverted.

**Implementation untouched.** The archive contains no `backend/`, `docs/`, `tools/`, `schemas/`,
`Makefile`, or `docker-compose.yml` path; the restore script additionally refused, by guard, to
write into any of them. `backend/uv.lock` is unchanged. No `.env` value was read. No Docker
volume was touched.

### CONSTRAINT — `14_DATA_BACKEND/code/backend/**` is FROZEN REFERENCE-ONLY

The restored set includes 177 files under `14_DATA_BACKEND/code/backend/`. This is **frozen
reference material**. It is **not**:

- an import target,
- a build input,
- a test target,
- an editable implementation source.

**The active implementation is `backend/**`, and only `backend/**`.** The reference tree sits at a
distinct path and does not shadow it. This constraint is binding on all future phases.

### Rollback

Rollback uses this restoration commit (`git revert`) or the exact enumerated restored paths.
`git reset --hard` and bare `git clean -fd` are **not** to be used: both are unbounded and could
destroy untracked implementation work outside the restore set.

### Status

Authority restored and verified. Phase 0.3 Rev4 correction planning resumes against the frozen
text. **Phase 0.4 not started.**

---

## 2026-07-13 — Phase 0.3 Rev4, Finding 6: non-live quality gates runnable and green

**Branch:** `phase-0.3-rev4-fixes`. Rev4 commits so far (one finding per commit, each revertible):
`cd88b1d` F0 · `8661712` F1 · `c5ac312` F2 · `cccc179` F3 · `68f7992` F4 · `24751eb` F5.
This entry records **F6 only**: making every non-live gate runnable and green from the repo root.

### Defects fixed (quality-gate wiring only — no architecture, no F0–F5 change)

1. `make lint` / `make type` / `make test` each ended in a `pnpm` command against `frontend/`,
   which is a `.gitkeep` skeleton until Phase 0.5. Every one exited **2** (`pnpm: command not
   found`), so the three aggregate gates could not pass from the root. **Fix:** each frontend step
   is now guarded by `@if [ -f $(FRONTEND)/package.json ]; then <cmd>; else echo "…skipping"; fi`.
   The guard prints a skip notice today and, once the skeleton lands, runs the real command whose
   nonzero exit still propagates (the `if …; then <cmd>; fi` compound returns `<cmd>`'s status).
2. `make type` ran `mypy app`, but `pyproject.toml` excludes `migrations/versions`, leaving
   `migrations/env.py` type-checked by nothing. **Fix:** `mypy app` → `mypy app migrations`
   (matches the standalone gate the CI will run).

No other files changed. `backend/uv.lock` untouched (the tokenizer/checker remain pure-stdlib —
no dependency resolution occurred). `.env` was never read.

### Gate evidence — run from the repository root (all exit 0)

Driver: `f6_gates.sh` — no `eval`, no `bash -c`, no failure-hiding pipes; each gate's real exit
code recorded; script exits nonzero if any gate fails. Result: **RESULT: PASS**, script exit 0.

| # | Gate | Result | exit |
|---|------|--------|------|
| 1 | `uv lock --check` | lock consistent with `pyproject.toml` | 0 |
| 2 | `uv sync --locked --all-extras --dev` | resolved, no lock mutation | 0 |
| 3 | `ruff check .` | All checks passed! | 0 |
| 4 | `ruff format --check .` | all files already formatted | 0 |
| 5 | `mypy app migrations` | Success, no issues | 0 |
| 6 | `lint-imports` | 5 contracts kept, 0 broken | 0 |
| 7 | `pytest --cov` | **717 passed, 11 skipped**, coverage **91.86%** (≥60 floor) | 0 |
| 8 | `make migration-check` | static gate clean tree | 0 |
| 9 | `alembic history` (offline; no PostgreSQL) | `<base> -> 0001_baseline (head)` | 0 |
| 10 | `make lint` | 3 backend gates + frontend-skip notice | 0 |
| 11 | `make type` | `mypy app migrations` + frontend-skip notice | 0 |
| 12 | `make test` | `pytest --cov -m "contract or unit or architecture"` (672 passed) + skip notice | 0 |

The 11 skipped in gate 7 are the live-PostgreSQL integration tests, which skip for the correct
missing-`SIXEYES_TEST_POSTGRES_ADMIN_URL` reason (F5 harness; live run is F7). Gate 9 validates the
Alembic config + revision graph **without** opening a database connection.

### Nonzero-exit propagation proof (gates fail loudly; F0–F4 still enforced)

Planted `backend/migrations/versions/9997_f6_probe.py` containing `op.drop_table("audit_events")`,
then ran the aggregate gate:

```
$ make migration-check
MIGRATION POLICY: FAIL - 1 violation(s)
  [PROTECTED_TABLE] ... drop_table on protected table 'audit_events'
make: *** [migration-check] Error 1     # exit=2 (nonzero)
$ rm -f backend/migrations/versions/9997_f6_probe.py
$ make migration-check                  # clean tree
... exit=0
```

The static gate caught the protected-table DROP (F0/F1 enforcement intact) and make propagated a
nonzero exit — the gate does not mask failures. Probe removed; working tree clean afterward.

### Status

F6 complete: every non-live quality gate runs green from the repository root and fails loudly on a
planted violation. **F7 (live isolated-PostgreSQL round-trip) not started — blocked on the operator
supplying `SIXEYES_TEST_POSTGRES_ADMIN_URL`. Phase 0.4 not started. Manual approvals remain enabled.**

---

## 2026-07-13 — Phase 0.3 Rev4, F2 correction (surfaced by the F7 live run)

**Finding.** The first-ever live online `alembic upgrade` against real PostgreSQL revealed that the
connection guard (`guard_before_cursor_execute` → `assert_statement_allowed`) rejected SQLAlchemy's
own reflection query — `pg_catalog.pg_table_is_visible`, emitted by Alembic's `has_table` check at
the start of **every** migration — with `DisallowedFunctionSql`. The online-listener path had never
executed against real PostgreSQL before (the integration harness always aborted earlier on the F5
config/namespace defects), so the over-block was latent. **This was not test-only:** `env.py` installs
the identical listener in production, so a real `make migrate` would have failed the same way — the
guard, as written, blocked all online migrations.

**Root cause.** `FUNCTION_ALLOWLIST` (F2) covered only functions a migration may call in its own SQL.
The online listener also sees SQLAlchemy/Alembic framework reflection SELECTs, which call read-only
`pg_catalog` introspection functions absent from the allowlist.

**Fix (reviewed, fail-closed preserved).** Added a separate `INTROSPECTION_FUNCTION_ALLOWLIST` of the
9 read-only catalog functions SQLAlchemy 2.0.51 emits (`format_type`, `pg_get_constraintdef`,
`pg_get_expr`, `pg_get_indexdef`, `pg_get_serial_sequence`, `pg_get_viewdef`, `pg_table_is_visible`,
`pg_type_is_visible`, `version`). The function-call gate now consults the union
`_ALLOWED_PG_CATALOG_FUNCTIONS`. The union is checked **only after** the existing pg_catalog-qualified /
unquoted / single-part checks, so a shadowed `public.<fn>` or a quoted name can still never match.
Destructive/side-effecting catalog functions (`dblink*`, `lo_*`, `pg_read_file`, `pg_*_backend`,
`setval`, …) remain rejected. No protected-table, append-only (F1), raw-SQL-template, or cast/money/UTC
(F2/F4) rule changed.

**Regression tests (two directions, `test_migration_rawsql_policy.py`).** Allowed: each of the 9
functions as `pg_catalog.<fn>(…)` and a representative `has_table` reflection query pass
`assert_statement_allowed`. Still rejected: `pg_catalog.pg_read_file/pg_terminate_backend/lo_import/
setval`, and the new names when unqualified / wrongly-schemaed / quoted.

**Evidence.** Full offline gate green from repo root, all exit 0: `uv lock --check`, `uv sync
--locked`, `ruff check`, `ruff format --check`, `mypy app migrations`, `lint-imports` (5/5),
`pytest --cov` (**734 passed, 11 skipped, 91.87%**), `make migration-check`, offline `alembic history`,
`make lint`/`type`/`test`. `backend/uv.lock` unchanged. The live 23/23 PostgreSQL proof remains
**pending the F7 rerun** — F7 is not complete and is not claimed here. Phase 0.4 not started.

---

## 2026-07-13 — Phase 0.3 Rev4, F7: live isolated-PostgreSQL verification (COMPLETE)

**What F7 delivered.** The integration suite ran end-to-end against the verified Phase 0.2 PostgreSQL
in disposable `sixeyes_migtest_*` databases. The first live run (before the F2 correction) surfaced two
F5 harness defects and one production guard defect; all three were fixed
(harness namespace/masking/preflight-ordering in this commit; guard over-block in `26b4653`), and the
rerun is fully green.

**Harness fixes in this commit (test/build tooling only; no enforcement change):**
- **Env-namespace collision (BUG A).** The operator admin URL and the throwaway-DB reference were
  `SIXEYES_`-prefixed, so the strict `RuntimeProfile` parser rejected them as unknown fields and every
  online/offline test failed closed for the wrong reason. Fixed by moving both out of the `SIXEYES_`
  namespace: operator var renamed `SIXEYES_TEST_POSTGRES_ADMIN_URL` → **`MIGTEST_POSTGRES_ADMIN_URL`**;
  DB reference is now `SIXEYES_DATABASE__URL_REFERENCE=env:MIGTEST_DB_URL`. The autouse fixture scrubs
  any inherited `SIXEYES_TEST_*` before the profile loads.
- **Preflight-disable ordering (BUG B).** The two online-listener tests seeded baseline while the
  malicious/procedural revision was already in the tree. Reworked so the malicious test keeps the
  preflight **enabled** (baseline+seed, then late-plant, reject before execution) and the procedural
  test disables the preflight **before** the baseline upgrade to isolate the connection listener — two
  distinct enforcement layers proven separately.
- **Credential redaction.** Every DSN is wrapped in a masked-`repr` `_SecretUrl`, so pytest fixture
  values and tracebacks show `postgresql+psycopg://sixeyes:***@…` — no password ever reaches output.

**Live evidence (`make migration-test` → `uv run --extra infra pytest -m integration`):**
- **23 passed, exit 0** (16 benign Alembic `path_separator` deprecation warnings). Full transcript:
  `docs/verification/evidence/f7-live-run-redacted.txt`.
- Proven against real PostgreSQL: `upgrade head` (no domain tables), `downgrade base` round-trip,
  second `upgrade head` repeatability, fail-closed with no configuration, static + offline(`--sql`
  before-emit) + **online connection-listener** rejection of the malicious *and* procedural revisions,
  the seeded `AUD-KEEPME` row surviving, the malicious revisions never stamped in `alembic_version`,
  and throwaway-DB create/drop.
- **Isolation confirmed by the operator:**
  `SELECT datname FROM pg_database WHERE datname LIKE 'sixeyes_migtest_%'` → **0 rows** (every
  throwaway dropped); the Phase 0.2 application-DB persistence marker
  (`SELECT value FROM phase02_persistence_test WHERE id = 1`) still reads **`persisted`** — the
  application database, its data, and the Phase 0.2 volumes were never modified.
- No `.env` value was read, printed, logged, or committed; `MIGTEST_POSTGRES_ADMIN_URL` came only from
  the operator shell and was unset afterward. `backend/uv.lock` unchanged.

### Status

F7 complete: the migration guard is proven end-to-end against real PostgreSQL, in isolation, with
protected data surviving and the application database untouched. **All seven Phase 0.3 Rev4 audit
findings (F1–F7) plus the drift fixes (F0) and the F2 reflection correction are now resolved. Phase 0.4
not started. Manual approvals remain enabled.**

---

## 2026-07-13 — Phase 0.3 Rev4 artifact close-out

Regenerated `TREE.txt` and `FILE_MANIFEST.json` from the exact deliverable tree and produced the
cumulative Phase 0.3 Rev4 COMPLETED ZIP. Deliverable boundary matches Rev3 (top-level config/docs +
`backend/`, `docs/`, `frontend/`, `schemas/`, `tools/`); the frozen authority trees
(`00_MASTER/`, `22_CLAUDE_HANDOFF/`, `14_DATA_BACKEND/`, `CLAUDE.md`, …) are inputs, not deliverables,
and are not packaged.

**Manifest:** 80 entries (SHA-256), 81 files including `FILE_MANIFEST.json` (which excludes only
itself). Every entry verified: exists, size matches, SHA-256 matches; no unlisted deliverable file; no
excluded artifact present (`.env*`, `.git/`, `backend/.venv/`, `__pycache__`, `.pytest_cache`,
`.mypy_cache`, `.ruff_cache`, coverage caches, `node_modules`, OS/editor junk, Claude job files, and the
local-only `docs/verification/evidence/f7-live-run-local.txt`). `backend/uv.lock` SHA-256
`7e9f5a2a…435c27` — unchanged since Phase 0.2.

**Two packaging decisions (operator-approved):**
- **`.env.example` excluded** from the deliverable to honor the literal `.env`/`.env.*` exclusion rule.
  It contains only `CHANGE_ME_local_dev_only` placeholders (no secret) and remains tracked in git
  (`.gitignore` still force-includes it); it is simply not packaged in the Rev4 artifact. This differs
  from Rev3, which packaged it.
- **Secret-reference resolver module now tracked.** `backend/app/infrastructure/secrets/__init__.py`
  and `resolver.py` are real application code (imported by `migrations/env.py`, 95 % test coverage) but
  were being ignored by the over-broad `secrets/` line in `.gitignore`, so they were untracked. The
  `.gitignore` was narrowed with a targeted `!backend/app/infrastructure/secrets/` negation (broad
  `secrets/` / `credentials/` protection preserved elsewhere), and the two files are now tracked and
  included in the deliverable (Rev3 had packaged them via a filesystem walk).

Phase 0.3 Rev4 artifact close-out complete; awaiting formal Phase 0.3 acceptance. **Phase 0.4 not
started. Manual approvals remain enabled.**

---

### DECISION D-9 — Non-execution guard policy (approved: Phase 0.4, this instruction)

**Context.** `PROJECT_CONSTITUTION §2` (Permanent non-execution boundary) is a
constitutional prohibition, but the frozen architecture nowhere states *how* to enforce
it in code. Phase 0.4 task 0.4.3 requires an executable guard, so the enforcement policy
below is an **engineering decision, not frozen authority**, and is recorded here so it is
auditable rather than buried in a test file. Implemented by
`backend/app/tests/architecture/test_non_execution_boundary.py`.

**Scope limit (honest).** Milestone 0 has no Signal type, no Trade type and no broker
adapter — no execution surface exists. The guard therefore proves **absence of
capability** and **prevents introduction**; it cannot prove behavioural compliance. The
behavioural guards (`MASTER_ACCEPTANCE_MATRIX`: "Non-ACTIVE Signals never show TAKE
TRADE", "Runtime states cannot auto-close Trades") belong to Milestones 7/9.
Per `CLAUDE_DEFINITION_OF_DONE`, a passing unit test alone is not completion.

#### D-9.1 Identifier policy — automatic versus manual

§2 forbids several actions **only when performed automatically**. It does not forbid
closing a Trade; it forbids closing a Trade *automatically*. Milestone 9 (Manual Trade
Management) exists precisely to close trades, move stops, change targets and modify
positions **under explicit human authorization** (§7).

- **Banned outright** (execution-facing under any authorization — SixEyes may never place
  or route an order at all): `place_order`, `route_order`, `send_order`, `submit_order`,
  `submit_exchange_message`.
- **Banned in `auto_` form only**: `auto_confirm_trade`, `auto_modify_position`,
  `auto_add_to_position`, `auto_move_stop`, `auto_change_target`, `auto_close_trade`,
  `auto_close_position`, `auto_close`; plus `auto_promote` (§12, "silently promote
  research changes to production").
- **Explicitly left permitted**: `close_trade`, `close_position`, `modify_position`,
  `add_to_position`, `move_stop`, `change_target`, `confirm_trade`, `create_order`
  (constructing a record is not placing an order), `record_fill`. A regression test
  asserts these stay permitted, so a future maintainer cannot "tighten" the guard into
  prohibiting the architecture the product is built to deliver.

Every banned identifier is keyed to the clause that forbids it, and a test asserts the
clause still exists verbatim in the frozen text (§2 *and* §12) — so the guard and the
constitution cannot drift apart together.

#### D-9.2 Reflective lookup and alias handling

Reflection is not an escape hatch. The scan resolves `getattr` / `setattr` / `delattr`
and the `__getattribute__` / `__getattr__` / `__setattr__` / `__delattr__` dunders,
reading **only the attribute-name argument position** (index 1 for the builtins, index 0
for the dunders) — so a forbidden-looking string in a `getattr` *default* is not a false
positive. Aliases are tracked to a fixed point: `g = getattr`, `from builtins import
getattr as g`, `import builtins as b; b.getattr`, `g = b.getattr`, `AnnAssign`
(`g: object = getattr`), and chains.

Module aliases are derived **only from real `Import` nodes**. A local variable named
`builtins` or `importlib` is not the module.

Subscripts are read as name resolutions **only on a genuine dynamic namespace**
(`globals()`, `locals()`, `vars()`, `__builtins__`, `<builtins|importlib>.__dict__`). An
ordinary mapping lookup — `config["eval"]`, `registry["import_module"]` — is data access
and is deliberately benign. A guard that cries wolf is a guard that gets switched off.

#### D-9.3 Dynamic import and dynamic code are refused, not parsed

`__import__`, `importlib.import_module`, `eval`, `exec` and `compile` are rejected in
`backend/app/**` production code, including every reflective route to them
(`getattr(importlib, "import_module")`, `importlib.__dict__["import_module"]`,
`globals()["__import__"]`, `__builtins__["__import__"]`), aliased and annotated forms, and
values assigned then called (`h = registry["import_module"]; h(...)`).

**Why refuse rather than inspect:** a static import allowlist is worthless if
`__import__("ib_insync")` walks past it — the module name is constructed at run time, so
no static analysis can establish what will load. This is the same conclusion
`migration_guard.py` reached for procedural SQL: partially parsing a construct that builds
its target at run time rebuilds the losing shape. Production has no approved
dynamic-plugin requirement; when one is approved it arrives with its own reviewed,
bounded loader. A locally-defined `def import_module(...)` is an ordinary function and is
not affected.

#### D-9.4 Declared-distribution allowlist (not a broker-SDK denylist)

**A denylist of broker SDKs was designed, then rejected as unsound.** No broker SDK is
execution-only: `ib_insync`, `ibapi`, `ccxt`, `alpaca-py`, `python-binance`, `schwab-py`,
`tastytrade`, `oandapyV20`, `MetaTrader5`, `robin-stocks` and `tradovate` every one ship
market data *and* order entry, because that is what a broker API is. Banning them by name
would prohibit read-only integrations the frozen tree explicitly permits
(`CLAUDE_BUILD_HANDOFF`: "Broker integrations remain read-only"; Rithmic and dxFeed are
**approved data providers** — GAP-004 / GAP-005), while still missing any SDK absent from
the list. Under the capability rule the denylist is provably empty — i.e. vacuous.

**Inverted to an allowlist.** Every distribution declared in `pyproject.toml` (runtime,
extras and dev) must appear in a reviewed, pinned set. **Any new dependency — broker SDK
or not — fails the gate until a human reviews it against §2.** This catches every
order-routing SDK, present and future, with no dual-use classification and no invented
package taxonomy. A companion test asserts the allowlist never grows *beyond* what is
declared, so it cannot silently pre-approve an unused package.

This is the control `import-linter` structurally cannot provide: its vendor-SDK contract
is **vacuous while those packages are uninstalled** (no import-graph edge exists to
break), and a declared-but-not-yet-imported dependency has no edge at all.

#### D-9.5 Production import-root mapping (separate from D-9.4)

A second, stricter control governs what `backend/app/**` may *import*. Each permitted
import root is **mapped to the reviewed distribution that provides it**
(`pydantic_settings` → `pydantic-settings`, etc.), and tests assert every mapped
distribution is both allowlisted and actually declared. The mapping — rather than a second
free-standing set — is what stops the two controls drifting apart.

Deriving the import allowlist *from* the distribution allowlist would have been a real
defect: it would silently permit `import pytest`, `import hypothesis` or `import mypy`
inside a production module. Dev tooling is an approved **dependency** and a forbidden
production **import**; a regression test proves this separation.

`botocore` is **not** authorised: it is a distribution separate from `boto3`, is not
declared, and no production module imports it (verified by scanning `backend/app/**`).
Authorising it would sanction reliance on an undeclared transitive dependency.

#### D-9.6 Execution ID-prefix rule (narrow)

`ID_PREFIXES` may not issue `ORD`, `ORDER`, `EXEC`, `EXE`, `ROUTE` or `ROUT`.
Deliberately narrow: **`FILL` is not forbidden** — a Fill is a *recorded* outcome of a
manually confirmed Trade (§7) — and `RT` (Runtime state) is legitimately issuable. A test
asserts `TRD` and `FILL` remain permitted.

**Honors:** `SIXEYES-CONSTITUTION-003 §2`, `§7`, `§12`; `SIXEYES-V3-FREEZE-RC1`
("No order routing", "No automated execution", "No automatic Trade closing", "No automatic
Strategy promotion"); `CLAUDE_DO_NOT_INVENT`; `CLAUDE_BUILD_HANDOFF` ("Broker integrations
remain read-only"). **No dependency added; `backend/uv.lock` unchanged.**

---

### DECISION D-8 — pytest coverage floor: 60 → 90 (approved: Phase 0.4, this instruction)

**The frozen architecture specifies no numeric coverage floor.** A search of `00_MASTER/`,
`01_PROJECT/`, `02_ARCHITECTURE/`, `17_TESTS_CERTIFICATION/`, `18_IMPLEMENTATION/`,
`20_DEPLOYMENT_OPERATIONS/`, `21_AUDIT_MIGRATION/` and `22_CLAUDE_HANDOFF/` for any coverage
number, tool, threshold or gate returns **no matches** (grep exit status 1). The RC1 tree
never mentions coverage at all. This floor is therefore an **operator-approved engineering
decision, not frozen authority**, and is recorded here so it is auditable rather than
presented as something the architecture demanded. **90 is not claimed to be mathematically
optimal, and it is not constitutionally mandated.**

#### The problem

`fail_under = 60` (`backend/pyproject.toml`, the only place it is defined — there is no
`.coveragerc`, `setup.cfg` or `tox.ini` to override it) sat against a measured **93.33%**.

That floor was not incapable of failing — a severe enough regression would have tripped it.
It was **decorative**: it tolerated roughly **33.33 percentage points** of coverage loss
before saying anything. A gate with that much slack does not defend the suite; it certifies
whatever is left.

#### The decision

`fail_under` **60 → 90**.

#### Why 90, and why not higher

Measured coverage is 93.33%, so 90 leaves **3.33 percentage points** of headroom. That gap is
deliberate. A floor set at or just beneath the current number ratchets on every incidental
fluctuation, and a floor that fails for reasons nobody caused is a floor people learn to
lower — which is how a coverage gate dies. 90 is high enough that a meaningful regression
fails the build, and loose enough to survive ordinary churn. It is a judgement call, not an
optimum. Ratchet upward only through a separately reviewed milestone decision.

#### What is deliberately NOT covered

`ids.py:102` remains uncovered and is *expected* to. `len(ts_hex) > 12` is unreachable
through the public contract: `datetime.max` (tz-aware UTC) yields `millis = 253402300800000`
→ hex `e677d21fdc00`, exactly 12 digits, and tripping it requires `millis >= 16**12`, i.e.
**year 10889**. It is dead defensive code, not a coverage gap.

It was not covered by feeding the generator a non-conforming duck-type (that tests defensive
internals, not public behaviour), and no `# pragma: no cover` was added (that is a production
change). Both would have meant bending the code or the test contract to serve a number —
precisely the behaviour this floor exists to discourage.

#### Enforcement was proven, non-destructively

**No test file was deleted, renamed, skipped, deselected, or edited to manufacture a
failure.** Doing so to "prove" a coverage gate would be the exact dishonesty the gate is
there to prevent. Instead, with the committed suite untouched:

| Step | Command | Expected | Observed |
|---|---|---|---|
| Measure C | `coverage json` (written **outside** the repo) | — | **93.33333333333333%** |
| Committed floor passes | `pytest --cov` (`fail_under = 90`) | exit 0 | exit **0** |
| Floor genuinely bites | `pytest --cov --cov-fail-under=94` (strictly above C, ≤ 100) | exit 1 | exit **1**, failing *solely* because coverage is below the temporary threshold |
| Committed config still passes | `pytest --cov` | exit 0 | exit **0** |

The `--cov-fail-under` override applies to that single invocation only: it does not touch
`pyproject.toml`, writes nothing to the repository, and leaves no residue.

**Honors:** `CLAUDE_DO_NOT_INVENT` (no frozen requirement is fabricated — the absence of one
is stated plainly); the D-1..D-7 precedent of recording engineering decisions explicitly
rather than burying them in configuration. **No dependency added; `backend/uv.lock`
unchanged. No production code modified. No test modified.**

---

## 2026-07-15 — Phase 0.4 close-out: PARTIAL / BLOCKED — 0.4.4 unresolved

**Phase 0.4 is NOT complete and NOT accepted. No acceptance tag is created.** Five of six tasks
are done and verified; **0.4.4 (contract/JSON-Schema parity) remains `[~]` PARTIAL/BLOCKED**.

### Why 0.4.4 is blocked

Four parity properties cannot be proven, and were deliberately **not faked**: property-name
parity, required-field parity, unknown-field rejection parity, and type/constraint parity for
all six fields. All four need a typed Python structure enumerating the six `research_identity`
fields. **None exists** — `app.domain.research.identity` has compiled patterns, validators, a
`SequenceRegistry` Protocol and `ResearchCodeAllocator`, but no dataclass, Pydantic model, or
TypedDict listing the fields; `app/schemas/` is an empty package; and the canonical schema
declares **no `required` array**, so for required-field parity *both sides are absent*.

Inventing a test-only binding would have made the tests green while asserting parity with
itself — manufacturing confidence in a guarantee production does not provide. That is the same
failure the migration guard was rebuilt twice to eliminate. The four are instead registered as
**fail-closed forward guards** that fire the moment a candidate typed binding appears
unregistered.

**Unblock condition:** a genuine canonical typed Python contract representing all six fields,
supporting all four blockers. Adopted in its authorized phase (contract adoption, Milestone 2+
— **not** Phase 0.4).

### Delivered (one concern per commit, each revertible)

| Commit | Scope |
|---|---|
| `678f2e8` | C1 — governance: `CLAUDE.md` still said "Phase 0.3 Rev3 / do not begin Phase 0.4" |
| `8a46619` | C2 (0.4.2) — import-linter: canonical layer order + API/infrastructure boundary |
| `ac5a71f` | C3 (0.4.3) — non-execution constitutional guard + **DECISION D-9** |
| `63844cf` | C4 — guard-completeness meta-tests + `backend_root` fixture |
| `daea1b2` | C5 (0.4.5) — adopted-helper tests; coverage 91.87% → 93.33% |
| `c5bb1e1` | C6 (0.4.4) — schema-parity harness, **PARTIAL/BLOCKED** |
| `8cab290` | C7 (0.4.1) — coverage floor 60 → 90 + **DECISION D-8** |
| `d8a0f52` | C8 — `make test`: 3 pytest runs → 1, complete suite, floor enforced |

### Final gate evidence — every command exited 0

| Gate | Result | exit |
|---|---|---|
| `uv lock --check` | lock consistent | 0 |
| `uv sync --locked --all-extras --dev` | resolved; no lock mutation | 0 |
| `ruff check .` | All checks passed! | 0 |
| `ruff format --check .` | all files formatted | 0 |
| `mypy app migrations` (strict) | Success, no issues | 0 |
| `lint-imports` | **7 kept, 0 broken** | 0 |
| `make test-unit` | 724 passed | 0 |
| `make test-arch` | 103 passed, 1 skipped | 0 |
| `make test-architecture` | 103 passed, 1 skipped (alias) | 0 |
| `make test-contract` | 70 passed | 0 |
| `make migration-check` | PASS — 1 migration complies | 0 |
| **`make test`** | **899 passed, 12 skipped, coverage 93.33%; `fail_under = 90` reached; nothing deselected** | **0** |

The single architecture skip is the domain-independence **forward guard**, correctly dormant
while `app.domain.research` is the only domain subpackage. The eleven others are the
live-PostgreSQL tests skipping for the correct reason. `make migration-test` is the sole
live-database path and is not part of the offline gate.

Full evidence: `docs/verification/PHASE_0_4_VERIFICATION.md`.

### What Phase 0.4 actually fixed

Three failure modes were **invisible to every gate the repository had**:

1. **A guard that did not exist.** `pyproject.toml` advertised the `architecture` marker as
   "dependency-direction and non-execution guards" and `Makefile` named the target the same —
   but `app/tests/architecture/` held only ACR-0001 ID guards. The label existed; the guard did
   not. `PROJECT_CONSTITUTION §2` had no executable enforcement at all.
2. **An unguarded layer passes `lint-imports` silently**, because a package named by no contract
   has nothing to break. And an **unmarked test module passes `pytest` silently**, because
   selection is by marker — it is collected by nothing and reported by nothing. Both are now
   caught by meta-tests.
3. **`make test` ran pytest three times** and enforced the coverage floor on the last of three,
   while its `-m` filter **deselected the entire integration category** — a "full offline gate"
   quietly running a strict subset. Now one invocation, complete suite, floor enforced.

### Decisions recorded

- **D-8** — coverage floor 60 → 90. The frozen architecture specifies **no numeric coverage
  floor**; 90 is an operator-approved engineering decision, not frozen authority, and is not
  claimed optimal. Enforcement proven **without touching a single test**.
- **D-9** — non-execution guard policy: the automatic-vs-manual identifier distinction (§2
  forbids these actions *automatically*, not at all — Milestone 9 must still close trades under
  human authorization); reflection and alias handling; dynamic-import and `eval`/`exec`/`compile`
  rejection; declared-distribution allowlisting; the production import-root mapping; the narrow
  execution ID-prefix rule.

### Documentation repair (A-7)

The C4 test `test_test_taxonomy.py` asserted the test-taxonomy divergence "is recorded in
`docs/ARCHITECTURE_LINKS.md`". **It was not.** An accepted artifact was making a claim about a
document that did not contain it. C9 adds the record — the backend's execution taxonomy
(`unit`/`integration`/`contract`/`architecture`, which are the pytest markers the gates select
on) versus the frozen `17_TESTS_CERTIFICATION/` certification taxonomy
(`unit`/`integration`/`security`/`performance`/`replay`/`chaos`, which stores contract tests
inside `unit/`), why they intentionally differ, which source is authoritative for which purpose,
and that `test_test_taxonomy.py` guards it against silent drift. **This is documentation repair
for an already accepted C4 decision, not a new architecture ruling.** No test, marker, directory
name, or test behaviour was changed.

### Observations recorded honestly

- **Alembic `path_separator` deprecation: NOT observed in Phase 0.4.** Measured **0 occurrences**
  across the offline gate. It appears only in the **Phase 0.3 F7 live run** and is already
  recorded there. Phase 0.4 therefore adds **no new finding** and creates **no deferral record**;
  the Phase 0.3 observation stands unchanged. Manufacturing a Phase 0.4 finding out of a Phase
  0.3 observation would be fabricating evidence.
- **Known documentation drift, not repaired here.** The `test_test_taxonomy.py` docstring still
  opens with *"`make test` selects `-m \"contract or unit or architecture\"`"*. C8 removed that
  marker filter. The docstring is stale on that point; its logic and assertions are unaffected
  and all pass. Recorded rather than silently amended, because C9's scope forbids editing the C4
  test.
- **`ids.py:102` uncovered by design.** `len(ts_hex) > 12` is unreachable through the public
  contract (`datetime.max` → exactly 12 hex digits; tripping it needs year 10889). Not covered
  with a non-conforming duck-type, and no `# pragma: no cover` added — both would bend code or
  contract to serve a number.

### Artifact

`SixEyes_Phase_0_4_PARTIAL.zip` — **PARTIAL, not COMPLETED.** It is not accepted, certified,
complete, or release-ready. `TREE.txt` and `FILE_MANIFEST.json` regenerated from the exact
deliverable tree; every entry verified (exists, size, SHA-256); one `SixEyes/` root; excluded
`.git/`, `.env*`, `backend/.venv/`, all caches, coverage artifacts, `node_modules`, OS/editor
junk, probe/temporary files, and the local-only
`docs/verification/evidence/f7-live-run-local.txt`. Deliverable ZIPs are **not tracked in git**
(no prior phase ZIP is), so the artifact is produced but not staged. `backend/uv.lock` SHA-256
`7e9f5a2a…435c27` — unchanged since Phase 0.2; no dependency added in Phase 0.4.

### Status

**Phase 0.4 PARTIAL/BLOCKED — 0.4.4 unresolved.** 0.4.1 `[x]` · 0.4.2 `[x]` · 0.4.3 `[x]`
(Milestone-0 caveat) · **0.4.4 `[~]`** · 0.4.5 `[x]` · 0.4.6 `[x]`.

No production code, test, `pyproject.toml`, `Makefile`, migration, dependency, import-linter
rule, or frozen-architecture file was modified in C9. **No Phase 0.4 acceptance tag. Manual
approvals remain enabled. Phase 0.5 not started.**

## 2026-07-16 — Phase 0.5 close-out: PARTIAL / BLOCKED — 0.5.3 and 0.5.5 unresolved; 0.5.4 carries a live-CI residual

Phase 0.5 (CI/CD pipeline and docs validation) closes PARTIAL/BLOCKED. Full evidence,
separated by class (committed / local command / workflow structural / live-CI-which-does-
not-exist), lives in `docs/verification/PHASE_0_5_VERIFICATION.md`.

### Commits

| Commit | Scope |
|---|---|
| `2d9eed9` | P1 — governance: CLAUDE.md authorizes Phase 0.5 |
| `d5d7712` | P2 (0.5.2) — stdlib docs-ID validator + Makefile repair + 14 tests |
| `8a14277` | P3 (0.5.1) — GitHub Actions workflow: offline gates + real-PostgreSQL migration job |
| `95f124d` | P4 (0.5.4) — stdlib secret scanner + boundary/type/secret fail-closed probes |

The close-out commit itself is deliberately not listed: a file cannot record the hash of
the commit that contains it. Its hash lives in the post-commit verification record and
`git log`.

### Task dispositions

0.5.1 `[x]` (evidence boundary: authored + structurally/locally validated; live green is
0.5.5's claim) · 0.5.2 `[x]` · 0.5.3 `[~]` no frontend file created; unblock = approved
Node/pnpm versions, genuine reviewed `pnpm-lock.yaml`, frozen-lockfile install, passing
frontend gates · 0.5.4 `[~]` command-level fail-closed proof for boundary/type/secret
exists and the workflow structurally invokes those commands, but a genuine GitHub
Actions negative run is absent · 0.5.5 `[~]` blocked: network; no run of any kind
exists · 0.5.6 `[~]` evidence recorded, Stage-1 proof incomplete.

### GAP-001

**The frozen GAP-001 record remains unchanged. Phase 0.5 records implementation evidence
and current disposition in the live verification layer.** Against the frozen resolution
text ("executable monorepo, dependency locks, local dev environment, CI"): backend
monorepo, uv lock, and dev environment are evidence-backed; CI is authored and locally
validated; the frontend half, its lockfile, and live CI execution remain open. **GAP-001
is NOT closed. E-6 unchanged. E-1 through E-7 all remain open.**

### Final gates (measured at close-out — measurements, not invariants)

`make lint` ruff clean, 56 files format-clean, import-linter **7 kept / 0 broken** ·
`make type` mypy strict clean (55 files) · `make test` **935 passed, 12 skipped,
93.33% coverage, floor 90 reached** · `make migration-check` PASS · `make docs-validate`
PASS (14 referenced IDs / 211 declarations) · `make secret-scan` PASS (822 tracked text
files / 13 reviewed hash-only allowlisted matches / zero new hits, measured pre-staging;
the close-out adds exactly one new tracked text file — the verification document — so
the post-staging pre-commit scan must report 823/13/0 and the commit may not be created
otherwise; the staged-state result is recorded in the staging verification output).

### Artifact

`SixEyes_Phase_0_5_PARTIAL.zip` — **PARTIAL, not COMPLETED**, produced at
`/Users/admin/Projects/` (outside the repository; deliverable ZIPs are not tracked — no
prior phase ZIP is) from the exact staged deliverable set. `TREE.txt` and
`FILE_MANIFEST.json` regenerated from that set: 94 manifest entries, 95 files including
the manifest; every existing manifest key preserved with its meaning, plus exactly one
narrowly reviewed additive metadata extension (`phase_0_5`). New deliverables packaged:
`.github/workflows/ci.yml`, `tools/docs_validation.py`, `tools/secret_scan.py`, their
committed tests, and `docs/verification/PHASE_0_5_VERIFICATION.md`. Excluded as always:
`.git/`, `.env*` (including `.env.example`), CLAUDE.md and the frozen authority trees
(inputs, not deliverables), `.claude/`, `backend/.venv/`, all caches, coverage
artifacts, `node_modules`, OS/editor junk, probe/temporary files, and the local-only
`docs/verification/evidence/f7-live-run-local.txt`. The reopened ZIP is verified entry
by entry (single `SixEyes/` root; every path, size, SHA-256 against the manifest;
excluded paths proven absent) and re-verified byte-identical after the commit. The ZIP's
own size and SHA-256 are recorded outside the repository only — a file inside the ZIP
cannot carry the ZIP's hash. `backend/uv.lock` SHA-256 `7e9f5a2a…435c27` — unchanged
since Phase 0.2; no dependency added in Phase 0.5.

### Status

**Phase 0.5 PARTIAL/BLOCKED — NOT accepted.** 0.5.1 `[x]` · 0.5.2 `[x]` · 0.5.3 `[~]` ·
0.5.4 `[~]` · 0.5.5 `[~]` · 0.5.6 `[~]`. Phase 0.4 remains PARTIAL/BLOCKED with 0.4.4
`[~]` (typed-contract unblock belongs to Milestone 2 or later). **Milestone 0 is NOT
accepted and NOT exited; no Phase 0.4, Phase 0.5, or Milestone 0 acceptance tag exists
or may be created; Milestone 1 has not begun. Manual approvals remain enabled.**

## 2026-07-19 — Phase 0.5 supplemental (LOCAL): frontend skeleton delivered, scanner suffixes, CI frozen-install — 0.5.3 → `[x]`; 0.5.4/0.5.5 remain `[~]`

Three independently reviewable commits landed after the 2026-07-16 close-out. This is a
documentation-only evidence record; no workflow, frontend, scanner, backend, manifest,
architecture, or frozen-authority file is modified by this entry.

### Commits recorded

| Commit | Scope |
|---|---|
| `57bc29d51fce5b14c5bfeb7c5869b3956dc01185` | secret scanner classifies frontend source suffixes (`.ts/.tsx/.js/.jsx/.mjs/.cjs/.html` added to `_TEXT_SUFFIXES` — SCANNED by rules R1–R4, never skipped/allowlisted; `.css` deliberately still fails closed). No frontend file added; no secret rule, allowlist entry, or fail-closed guarantee weakened. |
| `ceed9b17a359c12504d28286b8ad753b7ca669e2` | frontend skeleton + genuine pnpm lockfile (React 19 + TypeScript + Vite). Ten paths (supersedes `frontend/.gitkeep`): `package.json`, `tsconfig.json`, `vite.config.ts`, `eslint.config.js`, `index.html`, `src/main.tsx`, `src/App.tsx`, `src/App.test.tsx`, `pnpm-lock.yaml`. `packageManager pnpm@10.12.1`; `engines.node ">=24.18.0 <25.0.0"`; exact pins; no install lifecycle scripts; lockfile has 204 registry-only integrity resolutions (`registry.npmjs.org` only; no git/file/link/workspace/local/credential/floating source); no WebGL/charting/canvas/router/state/API-client/CSS-framework/auth/telemetry/browser-DOM dependency. |
| `2505a91fa27d247bfa2730d77be493e213fd46c7` | CI installs frontend dependencies from the frozen lockfile before the Make gates (gates job only, +25 insertions, `migration-postgres` byte-identical): `actions/setup-node@v4` pinned Node `24.18.0` (no cache), Corepack `pnpm@10.12.1`, a fail-closed version assertion, then `pnpm install --frozen-lockfile --ignore-scripts` before the first Make gate; no duplicate frontend lint/type/test commands. |

### Freshly measured local results (offline-capable; measurements, not invariants)

- frontend lint: **PASS**
- frontend typecheck: **PASS**
- frontend test: **1 file, 1 test passed**
- frontend build: **PASS**
- `make secret-scan`: **PASS — 832 tracked text files scanned, 13 allowlisted matches**
- `make lint`: **PASS** (ruff clean; 56 files format-clean; import-linter 7 kept / 0 broken)
- `make type`: **PASS** (mypy strict, 55 source files)
- `make test`: **942 backend tests passed, 12 skipped, plus 1 frontend test**
- coverage: **93.33%, above the 90% floor** (`Required test coverage of 90.0% reached`)
- `make migration-check`: **PASS** (1 migration complies)
- `make docs-validate`: **PASS — 14 referenced IDs against 211 authority declarations**
- workflow structural validation: **40/40 assertions passed**

The 12 backend skips are the eleven live-PostgreSQL integration tests skipping for the
correct reason (`MIGTEST_POSTGRES_ADMIN_URL` not set) plus the one dormant
domain-independence forward guard. Nothing was deselected; the full suite was collected.

### Evidence boundary (explicit)

- The results above are **freshly measured offline-capable local evidence**.
- The committed hosted workflow contains **Node 24.18.0, pnpm 10.12.1, and
  `pnpm install --frozen-lockfile --ignore-scripts`** before all existing Make gates.
- **The frozen-install runtime has not yet been exercised on GitHub-hosted runners.**
- **No genuine hosted fail-closed negative run exists yet.**
- **No genuine hosted PR-green run exists yet.**
- **Local validation does not satisfy 0.5.4 or 0.5.5.**
- **Phase 0.5 remains PARTIAL/BLOCKED.**
- **Phase 0.4 remains PARTIAL/BLOCKED with 0.4.4 `[~]`.**
- **Milestone 0 is not accepted or exited.**
- **Milestone 1 has not begun.**
- **No acceptance tag may be created.**

### Checklist effect

Task **0.5.3** (author frontend skeleton) is upgraded `[~]` → `[x]`: the skeleton files,
a genuine reviewed `pnpm-lock.yaml`, the recorded frozen-lockfile install, and passing
frontend gates now genuinely satisfy its criterion. **0.5.4 and 0.5.5 remain `[~]`**
because a genuine hosted GitHub Actions negative run and PR-green run still do not exist.
0.5.6, GAP-001, E-1–E-7, Milestone 0, and Phase 0.5 are **not** closed. `backend/uv.lock`
SHA-256 `7e9f5a2a…435c27` — unchanged; no dependency added.
