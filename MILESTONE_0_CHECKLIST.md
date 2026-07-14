# Milestone 0 — Repository Foundation: Implementation Checklist

**Scope authority:** `IMPLEMENTATION_ORDER.md` (Milestone 0),
`IMPLEMENTATION_STAGE_INDEX.md` (Stage 01). **Closes:** GAP-001.
**Gate rule:** Milestone 1 does not begin until every task below is **Completed**
and verified by tests (user process rule 4).

**Status legend:**

- `[ ] Not Started`
- `[~] In Progress` — includes `In Progress (blocked: network)` where completion
  needs package resolution / live services unavailable in this session.
- `[x] Completed` — implemented **and** its in-session verification passed.

Verification note: this session has network egress disabled. Tasks needing
`uv`/`pnpm`/Docker/live CI are authored here but completed in the user's
environment via `make`. See `BUILD_LOG.md` VERIFICATION entry.

**Delivered file-count reconciliation:** each delivery ships a cumulative ZIP with
a freshly regenerated `TREE.txt` and `FILE_MANIFEST.json`. The manifest enumerates
every archived file except itself and records both `manifest_entry_count` and
`total_files_including_manifest`. Exact counts for the current delivery are stated
in the delivery report and are self-verified against on-disk checksums.

---

## Phase 0.1 — Monorepo skeleton and tooling

- [x] 0.1.1 Create canonical monorepo directory tree per `SIXEYES-ARCH-REPO-001 §4`.
- [x] 0.1.2 Create test taxonomy dirs (`tests/unit|integration|contract|architecture`).
- [x] 0.1.3 Author `BUILD_LOG.md` and record decisions D-1..D-7 with correct
      approval provenance (D-1..D-5 earlier; D-6..D-7 later).
- [x] 0.1.4 Author this checklist.
- [x] 0.1.5 Author root `README.md`.
- [x] 0.1.6 Author `CONTRIBUTING.md` aligned to frozen `CONTRIBUTING.md`.
- [x] 0.1.7 Author `.gitignore` (secrets excluded; locks tracked; artifacts ignored).
- [x] 0.1.8 Author `.editorconfig`.
- [x] 0.1.9 Author `backend/pyproject.toml` — single-source tool config (D-7):
      ruff, mypy `--strict`, pytest, coverage, import-linter contracts.
- [x] 0.1.10 Author `backend/app/**/__init__.py` (15 package markers).
- [x] 0.1.11 Author `Makefile` canonical task surface.
- [x] 0.1.12 Author `.pre-commit-config.yaml` (ruff, secret scan, whitespace).
- [x] 0.1.13 Author `docs/ARCHITECTURE_LINKS.md` using real document IDs
      (dependency rules → `SIXEYES-ARCH-REPO-001 §5`; no invented IDs).
- [x] 0.1.14 Author `docs/adr/0001-milestone-0-foundation-decisions.md`.
- [x] 0.1.15 Add `.gitkeep` placeholders for empty tracked dirs
      (`frontend/`, `schemas/`, `tools/`).
- [x] 0.1.16 Generate `TREE.txt` (delivered hierarchy).
- [x] 0.1.17 Generate machine-readable `FILE_MANIFEST.json`
      (relative path, size, SHA-256, counts).
- [x] 0.1.18 Package single `SixEyes/`-rooted ZIP preserving full hierarchy and
      dotfiles; reconcile delivered file count.
- [x] 0.1.19 In-session verification: tree present; `pyproject.toml` + YAML parse;
      authored `.py` compile; manifest checksums self-consistent; no missing files.
- [x] 0.1.20 **Committed `backend/uv.lock` — COMPLETE.** User-generated from public
      PyPI and merged. Provenance verified: 61 packages; only `pypi.org` /
      `files.pythonhosted.org`; 60/60 external packages from
      `https://pypi.org/simple`; 539 sha256 hashes; **no private/internal registry
      URLs**; no git/path/url sources. `requires-python = ">=3.13"` (D-6).

## Phase 0.2 — Local services and configuration  *(delivered; do not begin Phase 0.3)*

- [x] 0.2.0 Makefile `lock` correction: split into `lock-backend` / `lock-frontend`
      / `lock` (recorded as CORRECTION in `BUILD_LOG.md`).
- [x] 0.2.1 Author `docker-compose.yml` — pinned PostgreSQL 16.4, Redis 7.4.1,
      MinIO (pinned release) with healthchecks and named volumes.
- [x] 0.2.2 Author `.env.example` — local-dev placeholders + application config as
      references only; verified no real secret values present.
- [x] 0.2.3 Implement typed `RuntimeProfile` config with documented precedence
      (`PRECEDENCE`: compiled defaults → env → file → db snapshot → runtime override).
- [x] 0.2.4 Fail closed on missing / malformed / prohibited (inline-secret) /
      unknown configuration (strict models + reference validator + `ConfigError`).
- [x] 0.2.5 Implement injected `Clock` (`SystemClock` / `FixedClock`); tz-aware UTC.
- [x] 0.2.6 Implement prefixed, time-sortable `PrefixedIdGenerator` with a validated
      prefix registry (`ID_PREFIXES`); unknown prefix fails closed.
- [x] 0.2.7 No global service locator: constructor injection only; enforced by the
      import-linter "Core does not depend on domain/services/api" contract.
- [x] 0.2.8 Unit tests for Clock + IDs authored **and verified in-session**
      (15 assertions mirrored against the real modules; pure stdlib).
- [x] 0.2.9 Unit tests for config (precedence / fail-closed / reference validation)
      **Completed** — independently verified: the pytest suite was executed under
      Python 3.13 in the user environment (23 tests passed, including all
      RuntimeProfile configuration tests).
- [x] 0.2.10 In-session verification: all new `.py` compile; YAML/TOML parse;
      `.env.example` secret-scan clean; Clock/IDs functional assertions pass.
- [x] 0.2.11 Live verification: `docker compose up` brings services healthy —
      **COMPLETE.** PostgreSQL, Redis, MinIO all `Up (healthy)` (real
      `docker compose ps`), logs clean, healthy again after restart. Evidence:
      `docs/verification/evidence/phase02-compose-ps-*.txt`, `*-service-logs*.txt`.
- [x] 0.2.12 CORRECTION 1 — strict secret-reference validation: scheme-only
      (`env:`/`vault:`/`file:` with non-empty target); reject bare tokens, empty
      targets, whitespace/control chars, credential URLs; non-secret error messages.
      Extracted to `app/core/references.py`; tests added; verified in-session.
- [x] 0.2.13 CORRECTION 2 — ID entropy: reject entropy not exactly 8 bytes with
      `IdError`; reword to "collision-resistant uniqueness"; canonical length and
      time-sortable prefix preserved. Tests added; verified in-session.
- [x] 0.2.14 CORRECTION — MinIO healthcheck switched from `mc ready local` (alias
      not preconfigured in the server image) to the documented liveness endpoint;
      command-availability decision tree documented; marked UNVERIFIED pending the
      Docker run.

### Phase 0.2 — correction round 2

- [x] 0.2.15 Quality-gate source fixes: wrapped layer `__init__.py` docstrings
      (line length); sorted imports in `test_ids.py`; restored a real
      `test_protocol_conformance` (removes the unused `IdGenerator` import);
      removed both unused `type: ignore` comments in `test_references.py`; added
      `Callable[[int], bytes]` annotation to the `test_ids.py` entropy parameter.
- [x] 0.2.16 Added `include_external_packages = true` to `[tool.importlinter]`.
- [x] 0.2.17 CORRECTION — fail-closed environment-key parsing. Extracted to
      `app/core/env_keys.py` (pure stdlib). Rejects with `ConfigError`: `SIXEYES_`,
      empty path segments, leading/trailing separators, non-canonical casing,
      invalid segments, duplicate normalized paths, and scalar-vs-nested collisions.
      Nothing is silently normalized, skipped, or overwritten. Tests:
      `test_env_keys.py`. Verified in-session.
- [x] 0.2.18 CORRECTION — scheme-specific reference grammar in `references.py`:
      `env:` must match `[A-Z_][A-Z0-9_]*`; `vault:` must be a normalized logical
      path (no URL scheme, no empty/`.`/`..` components, no query/fragment/userinfo);
      `file:` must be an absolute path (no URL scheme, no traversal, no
      query/fragment). Positive + negative tests added; error messages never echo
      submitted values. Verified in-session (46 reference assertions).
- [x] 0.2.19 **ACR-0001 — ID Namespace Reconciliation: APPROVED (2026-07-12) and
      IMPLEMENTED.** (a) `GEN`/`CAMP` removed from `ID_PREFIXES` + explicit
      `RESEARCH_RESERVED_PREFIXES` rejection; (b) `app/domain/research/identity.py`
      with grammars, validators, and `ResearchCodeAllocator` over a transactional
      `SequenceRegistry` port; (c) authoritative Genome grammar
      `^#[A-Za-z0-9]{3,}$`, case-sensitive, never case-folded (frozen uppercase-only
      outlier corrected under the ACR); (d) separate `*_record_id` internal fields.
      Guard tests + schema-parity tests added. ID registry is now **FINAL**.
- [x] 0.2.20 **Backend quality gates — COMPLETE.** SIM300 fix
      (`assert sorted(RESEARCH_RESERVED_PREFIXES) == ["CAMP", "GEN"]`) applied and
      present. Gates run in the user environment against sources byte-identical to
      this tree (diff-verified): `ruff check`, `ruff format --check`, `mypy --strict`,
      `import-linter` (5/5 contracts), `pytest --cov`.
- [x] 0.2.21a Docker **health** verification — **COMPLETE.** Real evidence committed
      (`docs/verification/evidence/`): `compose config`/`pull`/`up -d` PASS;
      PostgreSQL, Redis, MinIO all `Up (healthy)` before **and** after restart; logs
      reviewed, no fatal errors; volumes re-attached on restart.
- [x] 0.2.21b MinIO healthcheck — **RESOLVED/VERIFIED.** The `curl` branch applies
      (`curl` is present in the pinned image); container reports healthy. `UNVERIFIED`
      marker removed from `docker-compose.yml`.
- [x] 0.2.21c Docker **data-level persistence** — **COMPLETE (PROVEN).**
      `verify_persistence.sh` executed in the user environment: markers written to
      each service, stack restarted, all markers survived —
      `PASS postgres / PASS redis / PASS minio / RESULT: PASS / exit 0`. Evidence:
      `docs/verification/evidence/phase02-persistence-proof.txt`. Closes the earlier
      gap where only volume re-attachment was shown (`keys loaded: 0`).
- [x] 0.2.22 Research identity guard tests (generic generator rejects `GEN`/`CAMP`)
      and schema-parity tests (Python patterns == `schemas/research_identity.schema.json`
      == verbatim Frozen RC1 patterns). Verified in-session (20 assertions).

## Phase 0.3 — Migration and persistence tooling  *(Rev3 DELIVERED — awaiting verification)*

Scope authority: `SIXEYES-DATA-DB-001` (Database Architecture),
`SIXEYES-CONFIG-DI-001` (fail-closed startup, secret references only).
Foundation only: **no domain tables** are created in Milestone 0 — those arrive with
their owning services (Milestone 2+). Phase 0.3 delivers the migration *machinery*
and its guardrails.

- [x] 0.3.1 `backend/alembic.ini` — no `sqlalchemy.url`, no default password, no
      fallback DSN. Verified by test and by config validation.
- [x] 0.3.2 `backend/migrations/env.py` — online + offline modes, deterministic
      `target_metadata`, fail-closed config, no service locator, no domain tables.
- [x] 0.3.3 `backend/migrations/script.py.mako` — carries money/UTC/naming/protected-
      table checklist.
- [x] 0.3.4 `0001_baseline` — empty, no domain tables, immutable root identity.
      Policy documented in `docs/MIGRATION_POLICY.md`.
- [x] 0.3.5 **Audit/event protection — executable, two layers, no bypass.** Canonical
      16-table registry (`protected_tables.py`); runtime connection guard (`env.py`)
      covering Alembic ops *and* raw SQL; static `ast` gate (`tools/migration_check.py`).
      Fails closed on ambiguous destructive SQL. 31 assertions PASS.
- [x] 0.3.6 Money = fixed-precision `Numeric` + explicit currency (never Float/REAL);
      timestamps timezone-aware UTC. Enforced by `MONEY_FLOAT` / `NAIVE_TIMESTAMP` rules.
- [x] 0.3.7 Unit tests: `test_migration_guard.py`, `test_migration_policy.py`,
      `test_migration_config.py` — naming, baseline, money, UTC, DROP/TRUNCATE/rename/
      raw-SQL rejection, ambiguity fail-closed, safe-migration acceptance.
- [x] 0.3.8 Integration test authored: `test_migrations_postgres.py` — upgrade head,
      downgrade base, **second upgrade head (repeatability)**, fail-closed without config,
      guard on live connection. Runs in an **isolated throwaway DB**; Phase 0.2 volumes
      untouched. **[~] Execution pending in your environment (no DB in sandbox).**
- [x] 0.3.9 In-session verification: all modules compile; `alembic.ini` parses and
      declares no URL/credentials; 31 guard + 13 resolver assertions PASS;
      `migration-check` CLI returns 0 (baseline) and 1 (destructive).
- [x] 0.3.10 **Quality gates — non-live subset GREEN (Rev4 F6); live subset GREEN (Rev4 F7).**
      Non-live, from the repository root, all exit 0 (see BUILD_LOG 2026-07-13): `ruff check`,
      `ruff format --check`, `mypy app migrations` (strict), `lint-imports` (5/5), `uv lock
      --check`, `uv sync --locked`, `pytest --cov` (734 passed, 11 skipped, 91.87%),
      `make migration-check`, offline `alembic history`, and the aggregate `make lint`/`type`/
      `test`. Nonzero exit propagation proven with a planted `drop_table("audit_events")` probe
      (`make: *** Error 1`). **Live (F7): `make migration-test` = 23 passed, exit 0** against the
      Phase 0.2 PostgreSQL in isolated `sixeyes_migtest_*` throwaways (0 leftover DBs; app-DB
      persistence marker still `persisted`). Transcript:
      `docs/verification/evidence/f7-live-run-redacted.txt`. Admin URL supplied only via the shell
      as `MIGTEST_POSTGRES_ADMIN_URL` (non-`SIXEYES_`), never read from `.env`.
- [x] 0.3.14 **Rev4 (third post-audit correction) — COMPLETE.** One commit per audit finding
      on `phase-0.3-rev4-fixes`: F0 two-tier protected-table registry + money-policy drift fixes
      (`cd88b1d`); F1 guard rejects in-place mutation of the append-only tier, §8 (`8661712`);
      F2 fail-closed raw-SQL policy — no arbitrary function/cast/operator/CTE/`SET` (`c5ac312`);
      F3 static AST — import allowlist, bind-escape, dynamic-execution, indirection (`cccc179`);
      F4 `alter_column`/`Column` type enforcement — positive money/UTC allowlists, recursive
      (`68f7992`); F5 integration harness repaired and ready (`24751eb`); F6 non-live quality
      gates runnable and green (`35b39dd`); **F2 reflection correction** — online guard permits
      the 9 reviewed read-only `pg_catalog` introspection functions SQLAlchemy emits, dangerous
      catalog functions still rejected (`26b4653`, surfaced by the F7 live run, which showed the
      guard would otherwise block every online `alembic upgrade` including production `make
      migrate`); **F7 live isolated-PostgreSQL verification — 23 passed, exit 0, app DB untouched**
      (this commit). Manual approvals remain enabled.
- [x] 0.3.13 **Rev3 (second post-audit correction).** Procedural/dynamic SQL (`DO`,
      `CALL`, `EXECUTE`, functions/procedures/triggers/rules) refused unconditionally;
      raw SQL reduced to a **narrow allowlist** with all schema DDL refused (raw DDL
      bypassed the typed money/UTC checks); offline `--sql` now **validates a private
      buffer before emitting** (previously emitted then inspected); listener + preflight
      moved into importable modules so `env.py`'s **wiring is actually proven** by test.
      45 new regression tests + 5 new end-to-end tests.
- [x] 0.3.12 **Rev2 (post-audit corrections).** Guard rebuilt as a conservative SQL
      tokenizer + allowlist (all 9 reported bypasses closed); static preflight made
      mandatory inside `env.py` for **both** online and `--sql` offline runs; AST checker
      made alias-aware (keyword args, `op as operations`, `op.alter_column`,
      `batch_alter_table`, `getattr` -> fail closed); money/UTC checks made alias-aware
      (`Float as F`, `MoneyType = sa.Float`, `postgresql.TIMESTAMP(timezone=False)`);
      end-to-end regression tests added that prove the **real SQLAlchemy listener** blocks
      a malicious revision and that protected data survives.

### TRACKED — carried forward beyond Milestone 0 (do not close with Phase 0.3)

- [ ] **PROTECTED-REGISTRY EXTENSION (funded-rule version history).**
      `SIXEYES-DATA-DB-001 §8` lists "funded-rule version history" as append-only, but §4
      defines no unambiguous table name for it (`funded_rule_profiles` and
      `funded_rule_fields` are not clearly the *version history* table). The name was
      **deliberately not invented** (deferment accepted by audit).
      **REQUIRED ACTION:** when the **Accounts schema** defines the authoritative
      funded-rule history table (Milestone 2+), that table name **must** be added to
      `backend/app/infrastructure/database/protected_tables.py` (`EVENT_TABLES`), with a
      test asserting it is protected. Phase 0.3 must not be treated as having closed this.
      Owner: whoever authors the Accounts schema. Blocking for the Accounts migration.

- [ ] **RAW MARKET EVENT REFERENCES.** `§8` lists these as append-only; `§2` places them
      in object storage, not a relational table. Revisit if a relational reference table
      is ever introduced.

- [x] 0.3.11 `BUILD_LOG.md`, checklist, `TREE.txt`, `FILE_MANIFEST.json`,
      `docs/MIGRATION_POLICY.md`, `docs/ARCHITECTURE_LINKS.md`, verification evidence
      updated; cumulative ZIP delivered. **Phase 0.4 NOT started.**
- [x] 0.3.15 **Rev4 artifact close-out.** `TREE.txt` + `FILE_MANIFEST.json` regenerated from the
      exact deliverable tree (80 SHA-256 entries; 81 files incl. the manifest). Verified: single
      `SixEyes/` root, every entry exists with matching size + SHA-256, no unlisted deliverable file,
      no excluded artifact present (`.env*`, `.git/`, `.venv/`, all caches, `node_modules`, OS junk,
      Claude job files, local-only `f7-live-run-local.txt`), `backend/uv.lock` unchanged
      (`7e9f5a2a…435c27`). `.env.example` deliberately excluded from the deliverable per the literal
      `.env.*` rule (still tracked in git). The secret-reference resolver module
      (`backend/app/infrastructure/secrets/{__init__,resolver}.py`) — real code that the over-broad
      `secrets/` gitignore rule had left untracked — is now tracked and packaged. Cumulative Phase 0.3
      Rev4 COMPLETED ZIP produced. **Phase 0.4 NOT started.**

## Phase 0.4 — Test harness and architecture guards  *(not started)*

- [x] 0.4.1 Wire `pytest` layout, fixtures, coverage floor.
      **Layout + markers** shipped in Phase 0.1 and are now *enforced* rather than merely
      conventional: `app/tests/architecture/test_test_taxonomy.py` fails if a module in a
      category directory carries no matching marker — such a module is selected by NO gate and
      silently never runs.
      **Fixtures:** `app/tests/conftest.py`, the repository's first conftest. Exactly one
      fixture, `backend_root`, with two real consumers. No autouse fixtures and none that
      mutate the environment: `test_migrations_postgres.py` owns its own autouse `SIXEYES_*`
      scrub and is live-verified (Phase 0.3 F7); a root autouse fixture would silently apply to
      it. `repo_root` was deliberately **not** added — it would have had a single consumer, and
      an unused fixture is dead code that looks load-bearing.
      **Coverage floor:** `fail_under` **60 → 90** (`backend/pyproject.toml`
      `[tool.coverage.report]`, the only place it is defined), recorded as **DECISION D-8** in
      `BUILD_LOG.md`. The frozen architecture specifies **no numeric coverage floor** (searched
      across the authority trees; no matches), so 90 is an **operator-approved engineering
      decision, not frozen authority**, and is not claimed to be mathematically optimal. At the
      measured **93.33%**, the old floor of 60 tolerated roughly **33.33 percentage points** of
      regression before failing; 90 leaves **3.33 points** of headroom while making a
      meaningful regression fail the gate.
      **Enforcement proven, without touching a single test** (no test deleted, renamed,
      skipped, deselected, or edited): committed floor 90 → **exit 0**
      ("Required test coverage of 90.0% reached. Total coverage: 93.33%"); temporary CLI
      `--cov-fail-under=94`, strictly above the measured coverage → **exit 1**
      ("Coverage failure: total of 93 is less than fail-under=94") with **899 passed, 0
      failed**, so the failure is attributable solely to coverage; committed configuration
      rerun → **exit 0**.
- [ ] 0.4.2 Author `import-linter` contracts enforcing dependency direction.
- [ ] 0.4.3 Author non-execution guard test per `PROJECT_CONSTITUTION §2`.
- [~] 0.4.4 Author contract/JSON-Schema parity test. **PARTIAL / BLOCKED — not complete.**
      Harness delivered: `app/tests/contract/test_schema_parity.py`. **Provable now, and
      proven:** canonical-schema discovery with a fail-closed registry (an unregistered
      schema breaks the build); Draft 2020-12 / `$id` / `additionalProperties: false`; `$id`
      uniqueness; the six declared fields pinned; the three Python patterns identical to the
      schema; **the schema patterns identical to their FROZEN upstream**
      (`10_STRATEGY_GENOME_RESEARCH/**`) — closing the loop the existing literal-pinning test
      cannot; the ACR-0001 C-4 genome conflict resolution pinned (`vault_entry.schema.json`
      carries the superseded uppercase-only grammar); the `*_record_id` fields still opaque;
      formatter/validator round-trip against the schema.
      **BLOCKED — cannot be proven, and is NOT faked:** (1) property-name parity,
      (2) required-field parity, (3) unknown-field rejection parity, and (4) type/constraint
      parity for all six fields. All four need a typed Python structure enumerating the six
      `research_identity` fields. None exists: `app.domain.research.identity` has patterns,
      validators, a `SequenceRegistry` Protocol and `ResearchCodeAllocator`, but no dataclass,
      Pydantic model, or TypedDict listing the fields; `app/schemas/` is empty; and the schema
      declares no `required` array, so for required-field parity *both* sides are absent.
      Inventing a test-only binding would assert parity with itself and manufacture false
      confidence. The four are registered as **fail-closed forward guards**: they do not fail
      today merely because no binding exists, and they fail the moment a candidate typed
      binding appears unregistered.
      **UNBLOCK CONDITION:** a genuine canonical typed Python contract representing all six
      `research_identity` fields (`genome_id`, `campaign_id`, `generation_id`,
      `genome_record_id`, `campaign_record_id`, `generation_record_id`) supporting **all four**
      recorded blockers — property-name parity, required-field parity, unknown-field rejection
      parity, **and type/constraint parity for all six fields**. Adopted in its authorized
      phase (contract adoption, Milestone 2+ — **not** Phase 0.4). Only when every one of the
      four is implemented and covered may 0.4.4 become `[x]`.
- [ ] 0.4.5 Author unit tests for adopted deterministic scaffold helpers.
- [ ] 0.4.6 In-session verification: full `pytest` suite green offline.

## Phase 0.5 — CI/CD pipeline and docs validation  *(not started)*

- [ ] 0.5.1 Author `.github/workflows/ci.yml` (full gate + service containers).
- [ ] 0.5.2 Implement `tools/docs_validation`.
- [ ] 0.5.3 Author frontend skeleton (`package.json`, `tsconfig.json`,
      `vite.config.ts`, `eslint.config.js`, minimal `src/`; no WebGL libs).
- [ ] 0.5.4 CI fails closed on boundary violation, secret, or type error.
- [ ] 0.5.5 Live verification: CI green on a PR (blocked: network).
- [ ] 0.5.6 Update gap register: GAP-001 evidence-backed; Stage-1 items proven.

---

## Phase 0.2 acceptance status

**Phase 0.2: COMPLETE and FORMALLY ACCEPTED (2026-07-12).** Every task is `[x]`,
verified by tests and by real Docker health + data-persistence evidence.
**Authorized: begin Phase 0.3 only.** Phase 0.4 does not begin until Phase 0.3 is
complete and accepted.

---

## Phase 0.3 Rev2 — post-audit corrections (2026-07-12)

Phase 0.3 Rev1 was **NOT ACCEPTED**. An independent audit demonstrated nine working
bypasses of the regex migration guard. Corrections:

- [x] R2-1 Quality gates: stale `noqa` removed (RUF100 — `N`/`C` are not in the ruff
      `select` list, so `# noqa: N802`/`C901` were unused), imports sorted, quoted
      annotation removed, pytest `match=` regexes made raw, `_table_exists` returns
      `bool`, Alembic `Config` imported directly so mypy resolves it.
- [x] R2-2 Migration guard **rebuilt** as a conservative SQL tokenizer + allowlist
      (regex removed entirely). All nine audited bypasses rejected; every comma-list
      target inspected; `ONLY` understood; quoted/schema-qualified identifiers
      normalized; indirect destruction (`DROP SCHEMA`/`DATABASE`/`OWNED`, `REASSIGN
      OWNED`, `ALTER SCHEMA`) refused; `SET SCHEMA` and destructive `ALTER COLUMN`
      blocked; every statement in multi-statement SQL inspected; ambiguity fails closed.
      **No new dependency; `uv.lock` unchanged.**
- [x] R2-3 Static preflight is **mandatory** in `migrations/env.py`, in **both** online
      and offline (`--sql`) modes. `alembic upgrade head` cannot bypass policy.
- [x] R2-4 Static AST checker resolves aliases: aliased `op` imports, `o = op`
      assignment aliases, keyword table args, `alter_column`, `batch_alter_table` /
      `batch_op.*`. Unknown operation styles fail closed (`UNKNOWN_OP_STYLE`).
- [x] R2-5 Money/UTC policy is alias-aware: `Float as F`, `MoneyType = sa.Float`,
      `DateTime as DT`, `postgresql.TIMESTAMP(timezone=False)` are all caught;
      unresolvable types on policy-relevant columns fail closed (`UNRESOLVED_TYPE`).
      Valid `Numeric(18, 8)` and `DateTime(timezone=True)` still pass.
- [x] R2-6 End-to-end regression tests: a malicious revision is planted and proven to be
      rejected by the static gate, by `--sql` before emitting, and by the **real
      connection listener** during an online upgrade, with protected data unchanged.
      Regression tests added for every SQL and AST bypass.
- [ ] R2-7 **Live PostgreSQL verification — USER ACTION REQUIRED.** Cannot run in the
      build sandbox (no Docker daemon, no network egress). Run
      `docs/verification/verify_migrations.sh` and attach
      `docs/verification/evidence/phase03-migration-verification.txt`.
- [ ] R2-8 **Quality gates — USER ACTION REQUIRED.** `ruff`, `mypy`, `pytest` cannot be
      installed in the sandbox (no network egress). Run the five gates listed in
      `docs/verification/PHASE_0_3_VERIFICATION.md` §B.

## Tracked deferments (must be closed before the owning milestone completes)

- [ ] **D-REG-1 — Protected-registry extension for funded-rule version history.**
      `protected_tables.py` deliberately omits the funded-rule version-history table:
      `SIXEYES-DATA-DB-001 §4` does not give it an unambiguous name, and inventing one
      would be fabricating architecture. **When the Accounts schema defines the
      authoritative funded-rule history table, `protected_tables.py` MUST be extended to
      include it, with a regression test.** Owner: Accounts schema work (Milestone 2+).
      This item may not be silently dropped.
- [ ] **D-REG-2 — Raw market-event storage.** Raw market events are routed to object
      storage, not to a protected relational table. Revisit if that changes.

## Milestone 0 exit criteria (all must be `[x]` before Milestone 1)

- [ ] E-1 Every Phase 0.1–0.5 task Completed.
- [ ] E-2 `make setup lint type test` passes locally and in CI.
- [~] E-3 Committed `backend/uv.lock` present and provenance-verified (public PyPI).
      `pnpm-lock.yaml` arrives with the frontend skeleton (Phase 0.5).
- [ ] E-4 `migrate up/down` proven in CI against real Postgres. *(Phase 0.3)*
- [ ] E-5 Architecture guard + non-execution guard tests enforced in CI.
- [ ] E-6 GAP-001 closed with evidence per `CLAUDE_DEFINITION_OF_DONE`.
- [ ] E-7 `BUILD_LOG.md` current; no open blocking ACRs.
