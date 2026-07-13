# SixEyes v3 — Migration Policy

**Authority:** `SIXEYES-DATA-DB-001` (Database Architecture — §5 identifiers, §6 time,
§7 money, §8 append-only, §11 migrations) and `SIXEYES-CONFIG-DI-001` (typed
configuration; secret references only; fail closed).

This document is normative. Where it restates a frozen rule it cites the section; it
introduces no new architecture.

---

## 1. Configuration — no credentials, anywhere

`backend/alembic.ini` contains **no** `sqlalchemy.url`. This is not an omission to be
filled in: there is no connection URL, no default password, and no fallback DSN in the
INI file or in `migrations/env.py`.

The URL is resolved at run time by `migrations/env.py` through the approved path only:

```
RuntimeProfile (app.core.config)
  -> DatabaseConfig.url_reference     # a secret *reference*, e.g. env:DATABASE_URL
  -> resolve_reference()              # app.infrastructure.secrets.resolver
  -> engine
```

If the reference is absent, malformed, carries an inline credential, or cannot be
resolved, the resolver raises and **the migration fails closed**. `vault:` references
are not resolvable in Milestone 0 and fail with an explicit error rather than falling
back to a default — Vault-backed resolution arrives with the Vault milestone.

There is no global service locator: configuration is loaded once, at the composition
root of the migration process, and passed explicitly (`SIXEYES-CONFIG-DI-001`).

---

## 2. Revision identity, branching, and merging

**Revision identity is immutable.** A revision ID is fixed at the moment it merges and
is never renamed, renumbered, or rewritten. Rewriting history would break every
database that has already recorded that revision in `alembic_version`.

| Rule | Policy |
|---|---|
| **Naming** | `NNNN_slug` — zero-padded sequence, then a short snake_case slug. E.g. `0001_baseline`, `0002_signals_core`. Set by `file_template` in `alembic.ini`. |
| **Ordering** | The sequence number is for humans. The **real** order is the `down_revision` chain; never infer order from the number alone. |
| **Root** | `0001_baseline` is the root (`down_revision = None`). There is exactly one root. |
| **Branching** | Avoid branches. If two migrations land concurrently and both point at the same parent, resolve by **rebasing** the later one onto the earlier before merge — do not ship a fork. |
| **Merging** | If a branch does reach the shared branch, resolve it with an explicit `alembic merge` revision. Never edit an existing revision's `down_revision` to paper over a fork; that mutates published history. |
| **Immutability** | Once merged, a revision's `revision`, `down_revision`, and semantics are frozen. Corrections are made by a **new forward migration** (`SIXEYES-DATA-DB-001 §8`: corrections create new versions or compensating records). |

Forward migrations must be **deterministic** (§11): no wall-clock values, no random
identifiers, no environment-dependent branching in DDL. The same migration against the
same starting schema must always produce the same ending schema.

---

## 3. Downgrade policy

`SIXEYES-DATA-DB-001 §11`: **down migrations are not assumed safe.**

- A `downgrade()` is written where it is genuinely reversible, and is exercised in CI.
- Where a downgrade would **lose data**, it must not silently destroy it. State the
  fact in the migration docstring and `raise` in `downgrade()`.
- Downgrade is a development and rollback-rehearsal tool. The production recovery path
  for a bad migration is **forward-fix plus restore-from-backup** (§11 requires both a
  forward-fix and a restore plan), not a downgrade run against live data.
- `0001_baseline` is the one trivially safe downgrade: its `upgrade()` creates nothing.

---

## 4. Protected audit and event tables

`SIXEYES-DATA-DB-001 §11`: *"audit tables are never truncated by ordinary migration
scripts."* `§8`: append-only history is corrected by new records, never destroyed in
place.

**Canonical registry:** `backend/app/infrastructure/database/protected_tables.py`.
This is the single source of truth. It is imported by the runtime guard, the static
checker, and the tests. It is never restated anywhere else. Every name in it is taken
verbatim from `SIXEYES-DATA-DB-001 §4`.

### Enforcement is executable, in three checkpoints

| Checkpoint | Where | Catches |
|---|---|---|
| **Static gate** | `tools/migration_check.py` (`make migration-check`) | Parses each migration with `ast` before it ever runs — in review and CI. |
| **Mandatory preflight** | `migrations/env.py` -> `run_static_preflight()` | Runs the **same** static policy check automatically at the start of **every** migration run — online *and* offline (`--sql`). A developer cannot skip policy by running `alembic upgrade head` directly instead of `make migration-check`. |
| **Runtime guard** | `env.py` connection listener (online) / emitted-DDL scan (offline) | Inspects **every statement** actually sent to the database, including raw `op.execute()` SQL and anything an Alembic operation compiles into. |

The preflight is the important one: a gate that lives only in a `make` target is a gate
that gets bypassed the first time someone runs `alembic` directly.

### The SQL guard is a tokenizer, not a regex

An earlier revision used regular expressions and was **provably bypassable**. A single
regex match that sets a "resolved" flag will happily accept
`DROP TABLE safe_table, audit_events` — it matched the *first* table and stopped
looking. Regexes do not understand comma-lists, `ONLY`, quoting, or statement
boundaries. That approach was removed.

The guard now tokenizes SQL with a conservative, pure-stdlib lexer that understands
string literals, dollar-quoting, nested block comments, and quoted identifiers, splits
on top-level `;`, and classifies **every statement** against an allowlist. Specifically
it:

- inspects **every target** in a comma-separated table list, not just the first;
- understands PostgreSQL `ONLY` and trailing `*`;
- normalizes quoted and schema-qualified identifiers (unquoted names case-folded,
  quoted names case-preserved, per SQL rules);
- refuses **indirect** destruction outright: `DROP SCHEMA`, `DROP DATABASE`,
  `DROP OWNED BY`, `REASSIGN OWNED`, `DROP ROLE`/`USER`/`TABLESPACE`, `ALTER SCHEMA`,
  `ALTER DATABASE`. These can destroy protected tables without ever naming one;
- treats `ALTER TABLE ... SET SCHEMA` and destructive `ALTER COLUMN` (`TYPE`, `DROP`)
  as destructive — moving or retyping an audit table is not a safe change;
- on a protected table, permits **only** an additive allowlist (`ADD`, `VALIDATE`);
- refuses renaming or moving an *unprotected* table **into** a protected name or the
  protected `audit` schema;
- **fails closed** (`AmbiguousDestructiveSql`) on any destructive form it does not
  positively recognize, on an unterminated literal, or on dynamic/interpolated SQL.

### The AST checker is alias-aware

The static checker resolves the symbol table before judging a call, so none of these
slip through: `op.drop_table(table_name="audit_events")` (keyword arg),
`from alembic import op as operations`, `o = op` (assignment alias), `op.alter_column`,
`op.batch_alter_table` / `batch_op` (additive-only allowlist inside the batch),
`from sqlalchemy import Float as F`, `MoneyType = sa.Float`,
`from sqlalchemy import DateTime as DT`, and
`postgresql.TIMESTAMP(timezone=False)`.

Anything it cannot resolve — `getattr(op, name)(...)`, an unrecognized operation, an
unresolvable column type on a policy-relevant column, an unparsable file — is reported
(`UNKNOWN_OP_STYLE`, `UNRESOLVED_TYPE`, `UNPARSABLE`) and **fails the gate**. Unknown
styles are never assumed safe.

### Procedural and dynamic SQL is refused outright

`DO`, `CALL`, `EXECUTE`, `PERFORM`, and `CREATE`/`ALTER` of `FUNCTION`, `PROCEDURE`,
`TRIGGER`, or `RULE` are **refused in ordinary migrations, without inspecting their
bodies**.

This is not excessive caution; it is the only honest option. A procedural block is an
opaque *program*, not a statement:

```sql
DO $$ BEGIN EXECUTE 'TRUNCATE TABLE ' || target_name; END $$;
```

The victim's name does not exist in the SQL text — it is constructed at run time. No
static inspection can reveal it. The only alternatives are to implement a full PL/pgSQL
interpreter, or to refuse the construct. Partially parsing PL/pgSQL would rebuild exactly
the failure this guard was rebuilt to eliminate: a denylist wearing an allowlist's
clothes. So the construct is refused. `CALL wipe_audit()` is rejected even though it names
nothing destructive — precisely because it names nothing.

### Raw SQL is a narrow allowlist, not a denylist

Hand-written SQL passed to `op.execute()` is permitted **only** in these forms:

`SELECT`, `WITH`, `INSERT`, `UPDATE`, `DELETE`, `CREATE INDEX`, `CREATE UNIQUE INDEX`,
`DROP INDEX`, `COMMENT`, `ANALYZE`, `SET`.

Anything else — including all schema DDL — **fails closed** (`RAW_SQL_FORBIDDEN`).
Allowlisted forms are still subject to the full destructive analysis, so
`DELETE FROM audit_events` is still rejected.

**Schema changes must use Alembic/SQLAlchemy operations.** They are deliberately absent
from the allowlist because raw DDL silently bypasses the money (§7) and UTC (§6)
policies, which are enforced against *typed column objects*:

```sql
CREATE TABLE payments (amount FLOAT, created_at TIMESTAMP WITHOUT TIME ZONE);
ALTER TABLE audit_events ADD COLUMN amount FLOAT;
```

A type-level checker cannot see these. The fix is **not** to build a second, weaker type
checker over SQL text — that is a parser arms race with the same losing shape as the
original regex guard. The fix is to require schema changes to go through the operations
where the real checker already works.

Note the deliberate asymmetry: the *connection guard* must still permit `CREATE TABLE`,
because that is what a legitimate `op.create_table()` compiles into. The raw-SQL
allowlist is stricter than the connection guard, and applies to hand-written SQL only.

### Offline (`--sql`) validates before it emits

`alembic upgrade head --sql` generates SQL into a **private in-memory buffer**. The
complete text is validated, and only then written to the real destination. If validation
fails, **nothing is emitted** — not even partial output.

An earlier revision wrote to the output first and inspected afterwards. By then the
destructive statement had already escaped. Inspecting output after emitting it is not
validation.

### Fail closed on ambiguity

If a statement is destructive but its target **cannot be determined with confidence**,
the guard **rejects it**. A guard that guesses is not a guard. Write the table name as a
literal, or use the governed mechanism below.

### There is no bypass

Ordinary migrations cannot opt out. There is no flag, no environment variable, and no
`# noqa` that disables the guard or the preflight. This is deliberate: a bypass that
exists will be used under deadline pressure, which is precisely when the audit trail
matters most.

---

## 5. Governed emergency mechanism (destructive change to a protected table)

`SIXEYES-DATA-DB-001 §11`: *"destructive changes require backup and explicit
approval."* Such a change is therefore **not** an ordinary migration and must not be
performed by one. The governed path:

1. **Raise an ACR** (`docs/adr/`) stating what must be destroyed, why no
   append-only/compensating alternative works, and the blast radius.
2. **Explicit written approval** from the architecture owner. Approval is recorded in
   the ACR and in `BUILD_LOG.md`.
3. **Backup taken and verified restorable** before execution (§12 Backup and recovery).
4. The operation is authored as a **separate, separately-reviewed maintenance
   operation** — outside `migrations/versions/` — executed deliberately by an operator,
   never as part of an automatic `alembic upgrade`.
5. **Restore plan and forward-fix plan** documented before execution (§11).
6. The operation itself is recorded as an audit event.

This mechanism is intentionally **not implemented as code** in Milestone 0. Building a
destructive-operation runner before it is needed would create exactly the bypass this
policy forbids. It is specified here so that when it is needed, it is built under
change control rather than improvised.

---

## 6. Column conventions

### Money and price (`§7`)

- Fixed-precision `sa.Numeric(precision, scale)` — **never** `Float`, `REAL`, or
  `DOUBLE PRECISION` for persisted money. Binary floating point cannot represent
  decimal money exactly, and rounding error in a trading ledger is unacceptable.
- A currency amount carries an **explicit currency code** column. An amount without a
  currency is meaningless.
- Quantities/contracts are integers. Percentages/scores are bounded decimals.
- Frontend formatting never changes persisted precision.

Enforced by `make migration-check` (rule `MONEY_FLOAT`), which flags any column whose
name indicates money (`price`, `amount`, `cost`, `fee`, `pnl`, `balance`, …) declared
with a floating-point type.

### Timestamps (`§6`)

- Every timestamp is **timezone-aware UTC**: `sa.DateTime(timezone=True)`. Naive
  timestamps are rejected (rule `NAIVE_TIMESTAMP`).
- No timestamp field may be ambiguous about its meaning. Where market events are
  involved, keep exchange / provider / ingestion / processing / replay times as
  **distinct columns**; do not collapse them into one.

### Identifiers (`§5`)

- Internal primary keys are opaque and time-sortable; **public prefixed business codes
  are a separate column**. A public code (`SIG-…`, `#CAMP-01`) is never reused as the
  primary key, and a primary key is never exposed as a business code. See also
  `ACR-0001`, which fixed this for Research identities.

### Constraint and index names

Deterministic, from the naming convention in
`backend/app/infrastructure/database/naming.py`:

| Kind | Template |
|---|---|
| Primary key | `pk_%(table_name)s` |
| Unique | `uq_%(table_name)s_%(column_0_N_name)s` |
| Index | `ix_%(table_name)s_%(column_0_N_name)s` |
| Check | `ck_%(table_name)s_%(constraint_name)s` |
| Foreign key | `fk_%(table_name)s_%(column_0_N_name)s_%(referred_table_name)s` |

Without this, the database invents names that differ per environment and a downgrade
cannot reliably find the object it must drop. Do not hand-name constraints.

---

## 7. Why the baseline migration is empty

`0001_baseline` creates **no domain tables**, deliberately.

Per `SIXEYES-ARCH-REPO-001 §11` (build order) and `SIXEYES-DATA-DB-001 §4`, relational
tables belong to the services that own them and are authored with those services
(Milestone 2+). Milestone 0 delivers the migration *machinery*: configuration
resolution, naming conventions, the protected-table guard, and a proven up/down
round-trip.

Inventing schema here to make the migration look substantial would violate
`DO_NOT_INVENT` and would have to be unpicked later. The baseline does what a baseline
is for: it fixes an immutable root for the revision graph and proves the toolchain end
to end.

---

## 8. Commands

| Command | Purpose |
|---|---|
| `make migrate` | `alembic upgrade head` |
| `make migrate-down` | `alembic downgrade base` |
| `make migration-check` | Static policy gate (protected tables, raw SQL, money, UTC). Runs without a database. |
| `make migration-test` | Integration round-trip against the verified Phase 0.2 PostgreSQL. |

`make migration-test` requires `MIGTEST_POSTGRES_ADMIN_URL` (a maintenance-DB admin URL,
deliberately **outside** the `SIXEYES_` namespace so it never enters the runtime profile).
It is **not** defaulted to a credential-bearing DSN, and the tests run against an
**isolated throwaway database** (`sixeyes_migtest_*`) that is dropped afterwards — the
Phase 0.2 persistence volumes and the application database are never modified.

---

# Rev2 — Enforcement rebuild (post-audit)

The Phase 0.3 Rev1 guard was **regex-based and bypassable**. An independent audit
demonstrated nine working bypasses. Regex matching was removed entirely. This section
is normative.

## Why the regex guard failed

It matched a destructive verb, captured the **first** table, and set `resolved = True`.
Consequently all of these were permitted:

| Bypass | Root cause |
|---|---|
| `DROP TABLE safe_table, audit_events` | only the first list element was inspected |
| `TRUNCATE TABLE safe_table, audit_events` | same |
| `TRUNCATE TABLE ONLY audit_events` | `ONLY` was not modelled |
| `DELETE FROM ONLY audit_events` | `ONLY` was not modelled |
| `ALTER TABLE ONLY audit_events DROP COLUMN payload` | `ONLY` was not modelled |
| `ALTER TABLE audit_events SET SCHEMA archive` | form not modelled |
| `ALTER TABLE audit_events ALTER COLUMN payload TYPE text` | form not modelled |
| `DROP SCHEMA public CASCADE` | destroys protected tables without naming them |
| `DROP OWNED BY sixeyes CASCADE` | ownership-mediated destruction |

A guard that inspects one target and declares the statement resolved is not a guard.

## The replacement: conservative tokenizer + allowlist

`app/infrastructure/database/migration_guard.py` now **tokenizes** SQL — respecting
string literals, dollar quoting, nested block comments and quoted identifiers — splits
it into statements, and classifies each against an allowlist.

**No new dependency was introduced.** A structured SQL parser (e.g. `sqlglot`) was
considered and rejected for one reason: the build environment has no network egress, so
`uv.lock` cannot be regenerated, and a hand-written lockfile entry would be fabricated
evidence. A pure-stdlib conservative tokenizer was explicitly permitted and is what we
built. `uv.lock` is unchanged.

Normative rules:

1. **Every** target of a comma-separated list is inspected — never only the first.
2. PostgreSQL `ONLY` and trailing `*` are understood everywhere they may appear.
3. Quoted and schema-qualified identifiers are normalized; unquoted names are
   case-folded the way PostgreSQL folds them.
4. **Indirect destruction is refused outright**, target irrelevant: `DROP SCHEMA`,
   `DROP DATABASE`, `DROP OWNED`, `DROP ROLE`, `DROP USER`, `DROP TABLESPACE`,
   `REASSIGN OWNED`, `ALTER SCHEMA`, `ALTER DATABASE`. An ordinary migration has no
   business performing schema-, database- or ownership-level destruction.
5. On a **protected table**, `ALTER TABLE` is restricted to an **additive allowlist**:
   `ADD ...` and `VALIDATE CONSTRAINT`. Everything else — `RENAME`, `DROP COLUMN`,
   `SET SCHEMA`, `ALTER COLUMN ... TYPE`, `OWNER TO` — is refused. Syntax that does not
   exist yet is refused by default rather than allowed by default.
6. Renaming or moving an *unprotected* table **into** a protected name or schema is
   refused: it would shadow or impersonate the audit trail.
7. Every statement in multi-statement SQL is inspected.
8. **Fail closed:** any destructive construct the tokenizer cannot parse to completion
   raises `AmbiguousDestructiveSql`. Ambiguity is rejection, never permission.
9. `INSERT` into an audit table remains allowed — append-only means append *is* the
   supported operation; only destruction is blocked.

## Enforcement is mandatory, not opt-in

Policy is enforced in `migrations/env.py`, the one place every migration must pass
through — **not** only in `make migration-check`, which a developer can simply not run.

| Layer | Runs on | Blocks |
|---|---|---|
| Static preflight | `alembic upgrade` **and** `alembic upgrade --sql` | a violating revision, before any SQL is executed **or emitted** |
| Runtime listener | online upgrades | every statement sent to the connection, covering Alembic ops *and* raw `op.execute()` |
| Emitted-DDL guard | `--sql` offline mode | the generated DDL text before it is handed over |

`alembic upgrade head` and `alembic upgrade head --sql` therefore both abort on a
violating revision. There is **no bypass**: no flag, no environment variable, no comment
directive.

## Static policy resolves aliases

`migration_policy.py` builds a symbol table for each migration rather than
pattern-matching the literal names `op` and `sa`. It resolves aliased Alembic imports
(`from alembic import op as operations`), op aliasing by assignment (`o = op`), keyword
table arguments (`op.drop_table(table_name=...)`), `op.alter_column`,
`op.batch_alter_table` / `batch_op.*` (additive-only on protected tables), aliased types
(`from sqlalchemy import Float as F`, `MoneyType = sa.Float`) and dialect types
(`postgresql.TIMESTAMP(timezone=False)`).

**Unknown styles fail closed.** An unrecognized operation, a dynamic `getattr(op, ...)`
call, a non-literal table name, or a column type that cannot be resolved to a canonical
SQLAlchemy type is a violation (`UNKNOWN_OP_STYLE`, `PROTECTED_AMBIGUOUS`,
`UNRESOLVED_TYPE`), not a pass. Silence is never taken as safety.
