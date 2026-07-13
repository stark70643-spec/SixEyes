# Phase 0.3 Rev3 — Verification Evidence

Scope: second post-audit correction of migration and persistence tooling
(`SIXEYES-DATA-DB-001`, `SIXEYES-CONFIG-DI-001`).

This file separates **what was executed in the build sandbox** from **what must be run in
your environment**. Nothing is claimed that was not run. The sandbox has no network egress
and no Docker: `ruff`, `mypy`, `pytest`, SQLAlchemy, Alembic and PostgreSQL cannot be
installed or reached. The guard, the static checker and the resolver are pure-stdlib by
design, so those *can* be — and were — executed here.

---

## A. Response to each audit finding

| # | Finding | Correction |
|---|---|---|
| 1 | SIM102 ×3, import ordering ×2, formatting ×2, unused `type: ignore` | 3 nested `if`s collapsed; import order verified programmatically across all touched files; the stale `type: ignore[import-not-found]` removed (the listener now lives in a real module, so it no longer needs importing from `env.py`). **`ruff format` cannot be run here — see §C0. This is the one gate I cannot self-certify.** |
| 2 | Procedural / dynamic SQL bypass | **Refused unconditionally**: `DO`, `CALL`, `EXECUTE`, `PERFORM`, `CREATE`/`ALTER` `FUNCTION`/`PROCEDURE`/`TRIGGER`/`RULE`, `CREATE OR REPLACE ...`. Bodies are never parsed — see §B1. |
| 3 | Raw-SQL money/UTC bypass | Raw SQL is now a **narrow allowlist**; all schema DDL is refused (`RAW_SQL_FORBIDDEN`). Schema changes must use Alembic ops, where the typed money/UTC checks actually work. |
| 4 | Offline emitted before inspecting | `run_migrations_offline()` now emits into a **private `io.StringIO`**, validates the complete buffer, and writes to the real destination **only after** validation passes. On failure, nothing is emitted. |
| 5 | Listener wiring unproven | The listener moved out of `env.py` into `migration_guard.py` (a module a test *can* import). New test spies on the guard during a real `alembic upgrade` and asserts it fired — which can only happen if `env.py` registered it on the engine it built. |
| 6 | Regression tests | 45 new regression tests (`test_migration_rawsql_policy.py`) + 5 new end-to-end tests. |
| 7 | Live PostgreSQL | Suite authored; **requires your environment** — see §C2. |
| 8 | Delivery | This Rev3 cumulative ZIP. |

No ACR: these corrections strengthen enforcement of the frozen protection architecture;
they do not alter it.

---

## B. Executed in the build sandbox (real output)

### B1. Audit item 2 — procedural / dynamic SQL now REJECTED

```text
REJECTED [ProceduralSqlForbidden]: DO $$ BEGIN EXECUTE 'TRUNCATE TABLE audit_events'; END $$;
REJECTED [ProceduralSqlForbidden]: DO $$ BEGIN TRUNCATE TABLE audit_events; END $$;
REJECTED [ProceduralSqlForbidden]: CALL wipe_audit();
REJECTED [ProceduralSqlForbidden]: EXECUTE 'TRUNCATE TABLE audit_events';
REJECTED [ProceduralSqlForbidden]: CREATE FUNCTION wipe_audit() ... TRUNCATE audit_events ...
REJECTED [ProceduralSqlForbidden]: CREATE OR REPLACE FUNCTION f() ...
REJECTED [ProceduralSqlForbidden]: SELECT 1; DO $$ BEGIN TRUNCATE TABLE audit_events; END $$;   (multi-statement)
REJECTED [ProceduralSqlForbidden]: CREATE TRIGGER t AFTER INSERT ON signals EXECUTE FUNCTION wipe_audit();
```

`CALL wipe_audit()` is rejected **even though it names nothing destructive** — which is
the whole point. A procedural body can build its victim's name at run time, so no
inspection of the SQL text can establish what it will destroy. The construct is refused
rather than parsed. Partially parsing PL/pgSQL would recreate the exact failure mode the
guard was rebuilt to eliminate.

### B2. Audit item 3 — raw-SQL money/UTC bypass now REJECTED

```text
REJECTED [RAW_SQL_FORBIDDEN]: CREATE TABLE payments (amount FLOAT, created_at TIMESTAMP WITHOUT TIME ZONE)
REJECTED [RAW_SQL_FORBIDDEN]: ALTER TABLE audit_events ADD COLUMN amount FLOAT
REJECTED [RAW_SQL_FORBIDDEN]: CREATE TABLE p (fee REAL)
REJECTED [RAW_SQL_FORBIDDEN]: CREATE TABLE p (cost DOUBLE PRECISION)
REJECTED [RAW_SQL_FORBIDDEN]: CREATE TABLE p (created_at TIMESTAMP)
REJECTED [RAW_SQL_FORBIDDEN]: ALTER TABLE signals ALTER COLUMN price TYPE FLOAT
REJECTED [PROCEDURAL_SQL]   : op.execute("DO $$ ... $$")
```

### B3. No false positives

```text
Narrow raw allowlist still permits:
  PASS: SELECT 1
  PASS: INSERT INTO audit_events (id) VALUES ('AUD-1')   (append-only: appending is the point)
  PASS: UPDATE signals SET note = 'x' WHERE id = 1
  PASS: DELETE FROM signal_candidates WHERE stale
  PASS: CREATE INDEX ix_signals_created_at ON signals (created_at)

Allowlisted form still cannot touch protected data:
  REJECTED [ProtectedTableViolation]: DELETE FROM audit_events

Connection guard still permits Alembic-compiled DDL (or every real migration would break):
  PASS: CREATE TABLE signals (id SERIAL NOT NULL, amount NUMERIC(18,8), PRIMARY KEY (id))
  PASS: ALTER TABLE signals ADD COLUMN note TEXT
  PASS: CREATE TABLE alembic_version (version_num VARCHAR(32) NOT NULL)
  PASS: ALTER TABLE audit_events ADD COLUMN note TEXT   (additive on protected is allowed)
```

The asymmetry is deliberate: the **raw-SQL allowlist is stricter than the connection
guard**. Raw DDL is refused; Alembic-compiled DDL must pass, because that is what a
legitimate `op.create_table()` becomes.

### B4. Unit suites executed (pure-stdlib harness; real pytest not installable)

```text
app/tests/unit/test_migration_guard.py           83 passed, 0 failed
app/tests/unit/test_migration_policy.py          43 passed, 0 failed, 3 not runnable here
app/tests/unit/test_migration_rawsql_policy.py   45 passed, 0 failed     <- new (Rev3)
app/tests/unit/test_migration_config.py          17 passed, 0 failed
TOTAL                                           188 passed, 0 failed
```

The 3 not runnable here (`test_metadata_carries_the_naming_convention`,
`test_constraint_names_are_generated_deterministically`,
`test_target_metadata_defines_no_tables_in_milestone_0`) bind a real SQLAlchemy
`MetaData`, which is not installed in the sandbox. They run normally under real pytest.
They are reported as **not run**, not as passed, because they were not run.

### B5. Other sandbox checks — PASS

- All Phase 0.3 modules compile.
- Import ordering verified programmatically (stdlib / third-party / first-party) across
  every touched file.
- Zero remaining SIM102 nested-`if` sites in `migration_policy.py` (AST-verified).
- No line exceeds 100 characters.
- `migration_check` CLI: exit **0** on the compliant baseline.
- `migration_policy` still imports with **no `sqlalchemy` in `sys.modules`**.
- `backend/uv.lock` **unmodified**: SHA-256
  `7e9f5a2a81791e8c19ed6298bdfa9575bc619649edc8ca221b33c8dddf435c27`. No dependency added.

---

## C. NOT run in the sandbox — required in your environment

**No result is claimed for any of these.**

### C0. The one gate I cannot self-certify

`ruff format --check .` has now been flagged by two consecutive audits, and I still
**cannot run `ruff` here** (no network; it cannot be installed). I have hand-formatted to
the project's conventions and verified line length, import order and SIM102 by AST — but
formatting is a byte-level check and I will not claim it passes when I have not run it.

Please run once:

```bash
cd backend && uv run ruff format .      # normalizes; no semantic change
uv run ruff check --fix .
```

and commit the result. If it produces diffs, that is the sandbox's limitation, not a
defect in the logic — but I would rather say so than assert a green gate I cannot see.

### C1. Quality gates

```bash
cd backend
uv run ruff check .
uv run ruff format --check .
uv run mypy app
uv run lint-imports
uv run pytest --cov -m "contract or unit or architecture"
```

### C2. Live PostgreSQL verification (audit items 6 + 7)

```bash
make up
# Admin URL points at the *maintenance* database and is deliberately NON-SIXEYES_ so it
# never enters the strict runtime profile. The throwaway sixeyes_migtest_* databases are
# created/dropped from here; the application database is never written.
export MIGTEST_POSTGRES_ADMIN_URL=postgresql+psycopg://$POSTGRES_USER:$POSTGRES_PASSWORD@localhost:5432/postgres
make migration-check
make migration-test
# When finished:  unset MIGTEST_POSTGRES_ADMIN_URL
```

`make migration-test` (23 integration tests) proves against a real database:

1. `upgrade head` — succeeds; creates **no domain tables**.
2. `downgrade base` — round-trips.
3. **second `upgrade head`** — repeatability.
4. fail-closed with no configuration.
5. **static gate rejects** the malicious *and* the procedural revision.
6. **offline `--sql` emits NOTHING** when rejected (buffer asserted empty; `TRUNCATE`
   never appears in output) — including with the preflight monkeypatched off, which
   isolates the buffer and proves validate-before-emit.
7. **online upgrade is stopped by the real listener** registered by `env.py` — proven by
   spying on the guard during a *safe* real migration (it must fire), and separately by
   disabling the preflight so the listener alone must stop the procedural revision.
8. the seeded `AUD-KEEPME` row in `audit_events` **survives**, and the malicious revision
   is **not stamped** in `alembic_version`.

Tests run in an **isolated throwaway database** (`sixeyes_migtest_<uuid>`), dropped
afterwards. The Phase 0.2 application database and its persistence markers are **never
touched**.

### C3. Record the result

**Rev4 F7 live run — 2026-07-13 (PASS).** `make migration-test` → `uv run --extra infra pytest -m
integration` = **23 passed, exit 0** (16 benign Alembic `path_separator` deprecation warnings). Full
transcript: [`evidence/f7-live-run-redacted.txt`](evidence/f7-live-run-redacted.txt).

Isolation confirmed against the running Phase 0.2 stack:

```
SELECT datname FROM pg_database WHERE datname LIKE 'sixeyes_migtest_%';   -- (0 rows)
SELECT value FROM phase02_persistence_test WHERE id = 1;                  -- persisted
```

Every throwaway `sixeyes_migtest_*` database was dropped, and the Phase 0.2 application-database
persistence marker still reads `persisted` — the application database, its data, and the Phase 0.2
volumes were never modified. The admin URL was supplied only via the shell as
`MIGTEST_POSTGRES_ADMIN_URL` (non-`SIXEYES_`; never read from `.env`) and unset afterward. This run
required the Rev4 F2 reflection correction (`26b4653`): without it the guard blocked SQLAlchemy's own
`has_table` reflection query and no online migration — including production `make migrate` — could run.

Phase 0.3 Rev4 verification is complete. **Phase 0.4 not started.**
