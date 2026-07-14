# Phase 0.4 — Verification Evidence

**STATUS: PARTIAL / BLOCKED — 0.4.4 unresolved. Phase 0.4 is NOT complete and NOT accepted.**

Scope: test harness and architecture guards (`MILESTONE_0_CHECKLIST.md` 0.4.1–0.4.6).

Every result below was executed in this environment and its real exit status recorded.
Nothing is claimed that was not run.

---

## A. Why this phase is not complete

**Checklist 0.4.4 (contract/JSON-Schema parity) remains `[~]` PARTIAL/BLOCKED.**

Four parity properties cannot be proven and have **not** been faked:

1. property-name parity
2. required-field parity
3. unknown-field rejection parity
4. type/constraint parity for all six fields

All four require a typed Python structure enumerating the six `research_identity` fields.
**None exists.** `app.domain.research.identity` provides compiled patterns, validators, a
`SequenceRegistry` Protocol and `ResearchCodeAllocator` — but no dataclass, Pydantic model, or
TypedDict listing the fields. `app/schemas/` is an empty package. And the canonical schema
declares **no `required` array**, so for required-field parity *both sides are absent*.

Inventing a test-only binding would have made the tests green while asserting parity with
itself — manufacturing confidence in a guarantee production does not provide. The four are
instead registered as **fail-closed forward guards** that activate the moment a candidate
typed binding appears unregistered.

**Unblock condition:** a genuine canonical typed Python contract representing all six fields
(`genome_id`, `campaign_id`, `generation_id`, `genome_record_id`, `campaign_record_id`,
`generation_record_id`) supporting **all four** blockers above. Adopted in its authorized phase
(contract adoption, Milestone 2+ — **not** Phase 0.4). Only then may 0.4.4 become `[x]`.

**No Phase 0.4 acceptance tag exists, and none is created.**

---

## B. Final gate results — every command exited 0

| Gate | Result | exit |
|---|---|---|
| `uv lock --check` | lock consistent with `pyproject.toml` | **0** |
| `uv sync --locked --all-extras --dev` | resolved; no lock mutation | **0** |
| `ruff check .` | All checks passed! | **0** |
| `ruff format --check .` | all files formatted | **0** |
| `mypy app migrations` (strict) | Success, no issues | **0** |
| `lint-imports` | **7 contracts kept, 0 broken** | **0** |
| `make test-unit` | 724 passed | **0** |
| `make test-arch` | 103 passed, 1 skipped | **0** |
| `make test-architecture` | 103 passed, 1 skipped (alias) | **0** |
| `make test-contract` | 70 passed | **0** |
| `make migration-check` | PASS — 1 migration complies | **0** |
| **`make test`** | **899 passed, 12 skipped, coverage 93.33%** | **0** |

**Primary result, asserted explicitly:**

- 899 passed ✅
- 12 skipped ✅
- coverage **93.33%** ✅
- committed `fail_under = 90` reached — *"Required test coverage of 90.0% reached"* ✅
- **nothing deselected** ✅

The single architecture skip is the domain-independence **forward guard**, correctly dormant
while `app.domain.research` is the only domain subpackage; it activates automatically when a
second lands. The eleven remaining skips are the live-PostgreSQL integration tests, which skip
for the correct reason (`MIGTEST_POSTGRES_ADMIN_URL is not set`). `make migration-test` remains
the sole live-database path and is **not** part of this offline gate.

---

## C. What each task delivered

### 0.4.1 — pytest layout, fixtures, coverage floor ✅

Layout and markers shipped in Phase 0.1; they are now **enforced** rather than conventional —
`test_test_taxonomy.py` fails if a module in a category directory carries no matching marker.
Such a module is selected by no gate and silently never runs.

`app/tests/conftest.py` is the repository's first conftest: exactly one fixture, `backend_root`,
with two real consumers. **No autouse fixtures**, and none that mutate the environment —
`test_migrations_postgres.py` owns its own autouse `SIXEYES_*` scrub and is live-verified
(Phase 0.3 F7); a root autouse fixture would silently apply to it. `repo_root` was deliberately
**not** added: it would have had a single consumer.

Coverage floor `fail_under` **60 → 90** (**DECISION D-8**). The frozen architecture specifies
**no numeric coverage floor**, so 90 is an operator-approved engineering decision, not frozen
authority, and is not claimed to be optimal. At 93.33%, the old floor of 60 tolerated ~33.33
percentage points of regression before failing. Enforcement was proven **without touching a
single test**: floor 90 → exit 0; temporary `--cov-fail-under=94` → exit 1 with 899 passed / 0
failed, so the failure was attributable solely to coverage; committed config rerun → exit 0.

### 0.4.2 — import-linter contracts ✅

5 → **7 contracts**, both additions authority-backed (`SIXEYES-ARCH-REPO-001 §5`, `§3`):

- **`layers`**: `app.api > app.services > app.domain > app.core`. The pre-existing contracts were
  all pairwise `forbidden` and structurally **cannot** detect a cycle or an inverted
  `services → api` import.
- **`forbidden`**: `app.api ↛ app.infrastructure` (routers must go through services).

Proven non-vacuous by planted probes: a `services → api` import breaks **only** the layers
contract (6 kept, 1 broken) — that edge is invisible to every pre-Phase-0.4 contract.

**Deliberately not contracted, and recorded in `pyproject.toml`:** `app.domain → app.repositories`
is **allowed** by §5 ("Domain Service → Repository Interface") and must not be forbidden.
`app.models`, `app.schemas`, `app.repositories`, `app.workers` are **not** placed in the layer
order: §4 defines package contents for core/domain/infrastructure/services only, and §5 never
establishes whether `app.repositories` holds interfaces or implementations. All four are empty
today, so ordering them would invent architecture. Tracked as a deferral; `test_layer_boundaries.py`
fails if a deferred package **gains production content**, so the exemption cannot outlive its
justification.

### 0.4.3 — non-execution constitutional guard ✅ *(Milestone-0 scope; see caveat)*

`test_non_execution_boundary.py`, 82 tests, six fail-closed controls (**DECISION D-9**): direct
capability scan · reflective-lookup scan with alias tracking · dynamic import/`eval`/`exec`/`compile`
rejection · declared-distribution allowlist · production import-root mapping · execution ID-prefix
guard. Anchored to `PROJECT_CONSTITUTION §2` and `§12` verbatim, so guard and constitution cannot
drift apart.

Two rulings the frozen text forced:

- **§2 forbids these actions *automatically*, not at all.** Milestone 9 (Manual Trade Management)
  exists to close trades, move stops and modify positions under human authorization (§7). The guard
  bans `auto_close_trade`, not `close_trade`, and a regression test asserts the manual names stay
  permitted — so nobody can "tighten" it into blocking approved architecture.
- **A broker-SDK denylist is unsound.** No broker SDK is execution-only: `ib_insync`, `ccxt`,
  `alpaca-py` et al. all ship market data *and* order entry. Banning them by name would prohibit
  read-only integrations the frozen tree permits (Rithmic and dxFeed are approved data providers,
  GAP-004/005) while missing any SDK not listed. Under the capability rule that denylist is provably
  empty — vacuous. Inverted to an allowlist.

Proven by 33 probes planted in production code (23 malicious blocked, 9 benign allowed, 1
unreviewed dependency blocked) plus a probe-free state check: 34 assertions, 0 failures.

> ⚠️ **CAVEAT — Milestone-0 scope only.** Milestone 0 has no Signal type, no Trade type, and no
> broker adapter. The guard therefore proves **absence of capability** and **prevents
> introduction**; it cannot prove behavioural compliance. The behavioural guards
> (`MASTER_ACCEPTANCE_MATRIX`: "Non-ACTIVE Signals never show TAKE TRADE", "Runtime states cannot
> auto-close Trades") belong to Milestones 7/9. Per `CLAUDE_DEFINITION_OF_DONE`, a passing unit test
> alone is not completion.

### 0.4.4 — contract/JSON-Schema parity ❌ **PARTIAL / BLOCKED** — see §A

Harness delivered (`test_schema_parity.py`, 34 tests). **Proven:** fail-closed schema registry ·
Draft 2020-12 / `$id` / `additionalProperties: false` · `$id` uniqueness · the six fields pinned ·
Python patterns ≡ schema patterns · **schema patterns ≡ their FROZEN upstream** (the existing test
pins RC1 as *literals*, which cannot catch the literal and the schema drifting *together*; this
reads the actual frozen files) · the ACR-0001 C-4 conflict pinned (`genome.schema.json` says
`^#[A-Za-z0-9]{3,}$`, `vault_entry.schema.json` says `^#[A-Z0-9]{3,}$`; ACR-0001(c) ruled the
mixed-case grammar authoritative and the uppercase-only grammar superseded) · `*_record_id` fields
still opaque · formatter round-trip.

### 0.4.5 — unit tests for adopted deterministic helpers ✅

`migration_preflight.py` sat at **0% coverage** — and it is a **gate**: it is what `migrations/env.py`
calls before both the online and offline (`--sql`) run. Nothing proved it worked unless a database
happened to be available. Now **100%**, offline, with no database.

`errors.py` had no test file. Coverage was already 100% (classes execute on import), so the untested
thing was the **contract**: `SIXEYES-CONFIG-DI-001` requires startup to fail closed, which is only
keepable if a caller can catch every SixEyes failure in one place.

`versioned_config_file()` was named in `PRECEDENCE` but had never been exercised directly by unit
tests. All arms now covered (90% → **100%**). `ids.py` negative-epoch branch covered (91% → **95%**).

**10 Hypothesis properties**, 100 examples each, **0 invalid** (no `assume()` filtering): `Clock`
normalises **any IANA timezone** to UTC at zero offset; `PrefixedIdGenerator` **time-sortability** —
chronological order implies *lexicographic* order of the timestamp prefix, the invariant the
zero-padding exists to guarantee and one a single hardcoded 5 ms example cannot establish.

Coverage **91.87% → 93.33%**.

### 0.4.6 — full suite green offline ✅ — see §B

---

## D. Deliberately uncovered, and why

**`ids.py:102`** — `len(ts_hex) > 12` → `IdError("timestamp exceeds sortable width")`.

It is **unreachable through the public contract**. `datetime.max` (tz-aware UTC) yields
`millis = 253402300800000` → hex `e677d21fdc00`, exactly 12 digits. Tripping it requires
`millis >= 16**12 = 281474976710656`, i.e. **year 10889** — beyond `datetime.max`. Reaching it needs a
`Clock` that violates its own protocol by not returning a `datetime`.

It was **not** covered with a non-conforming duck-type (that tests defensive internals, not public
behaviour), and **no `# pragma: no cover` was added** (that is a production change). Both would mean
bending the code or the test contract to serve a number. It is dead defensive code, not a gap.

---

## E. Observations recorded honestly

**Alembic `path_separator` deprecation — NOT observed in Phase 0.4.** Measured: **0 occurrences**
across the offline gate. It appears only in the **Phase 0.3 F7 live run** and is already recorded
there (`BUILD_LOG.md`, `PHASE_0_3_VERIFICATION.md` — "16 benign Alembic `path_separator` deprecation
warnings"). Phase 0.4 therefore adds **no new finding** and creates no deferral record; the Phase 0.3
observation stands unchanged. Manufacturing a Phase 0.4 finding from a Phase 0.3 observation would be
fabricating evidence.

**A-7 taxonomy divergence — documentation repair.** The C4 test `test_test_taxonomy.py` asserted that
the divergence "is recorded in `docs/ARCHITECTURE_LINKS.md`". It was **not**. C9 adds that record, so
the accepted artifact's statement becomes true. No test, marker, directory, or behaviour changed.

**Known documentation drift (not repaired here).** The same `test_test_taxonomy.py` docstring opens
with *"`make test` selects `-m \"contract or unit or architecture\"`"*. C8 removed that marker filter —
`make test` now collects the complete suite. The docstring is therefore **stale on that point**. The
test's logic and assertions are unaffected and all pass. It is recorded rather than silently amended
because C9's scope explicitly forbids editing the C4 test.

---

## F. Not run in this phase — nothing claimed

- **Live PostgreSQL.** Phase 0.4 is entirely offline. `make migration-test` was not re-run; no
  database was touched; the Phase 0.2 volumes, application database, and persistence markers are
  untouched by construction. The Phase 0.3 F7 evidence stands unchanged.
- **CI, `tools/docs_validation`, frontend.** These are Phase 0.5 (`make docs-validate` remains a
  declared-but-broken target). **Phase 0.5 has not started.**

---

## G. Status

**Phase 0.4 PARTIAL/BLOCKED — 0.4.4 unresolved.**

0.4.1 `[x]` · 0.4.2 `[x]` · 0.4.3 `[x]` *(Milestone-0 caveat)* · **0.4.4 `[~]` PARTIAL/BLOCKED** ·
0.4.5 `[x]` · 0.4.6 `[x]`

The artifact is named **`SixEyes_Phase_0_4_PARTIAL.zip`** — not `COMPLETED`. It is **not** accepted,
certified, complete, or release-ready. **No Phase 0.4 acceptance tag is created.** Manual approvals
remain enabled. **Phase 0.5 not started.**
