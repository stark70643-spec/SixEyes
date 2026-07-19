# Phase 0.5 — Verification Evidence

**Status: PARTIAL / BLOCKED. Phase 0.5 is NOT accepted. Milestone 0 is NOT accepted and
NOT exited. No acceptance tag exists or may be created. Milestone 1 has not begun.**

Commits covered (the Phase 0.5 implementation commits, in order):

| Commit | Scope |
|---|---|
| `2d9eed99a8560b5523116d4139f5c11a0e0875ab` | P1 — governance: CLAUDE.md authorizes Phase 0.5 |
| `d5d7712f094e2d2ab30031bc2d24f89aff3dc026` | P2 (0.5.2) — stdlib docs-ID validator + Makefile repair + 14 tests |
| `8a142778dc9fbb3ae4ec543d8c39b54e68188dd7` | P3 (0.5.1) — GitHub Actions CI workflow: offline gates + real-PostgreSQL migration job |
| `95f124d48ab9a2cda5b5f752f6b201fe25d6b8bc` | P4 (0.5.4) — stdlib secret scanner + boundary/type/secret fail-closed probes |

The Phase 0.5 close-out commit itself is deliberately **not** referenced here: a file
cannot record the hash of the commit that contains it. That hash appears only in the
post-commit verification record and the repository history.

## A. Why this phase is not complete

- **0.5.3 `[~]` PARTIAL/BLOCKED — no frontend file was created.** Unblock conditions:
  approved Node and pnpm versions; a genuine generated-and-reviewed `pnpm-lock.yaml`;
  frozen-lockfile installation; passing frontend gates (the Makefile already wires
  frontend lint/typecheck/test conditionally on `frontend/package.json`).
- **0.5.4 `[~]` — live-CI evidence residual.** Command-level fail-closed behavior is
  proven (see C) and the committed workflow structurally invokes those commands, but a
  genuine GitHub Actions negative run has never been observed. The checklist wording
  makes CI itself the subject; marking `[x]` would claim CI behavior never observed.
- **0.5.5 `[~]` — blocked: network.** No GitHub Actions run of any kind exists. Unblock:
  open a PR from an authorized networked environment and record the real run URL, the
  green result (feeding E-2/E-4/E-5), and one observed negative run (upgrading 0.5.4).
- Phase 0.4 remains PARTIAL/BLOCKED with 0.4.4 `[~]` — unchanged by this phase; its
  typed-contract unblock belongs to Milestone 2 or later.

## B. Final gate results — measured values, not invariants

Every command below exited 0 at close-out (re-run after the close-out edits; totals are
measurements at that moment and are expected to change as the suite grows):

| Command | Measured result |
|---|---|
| `make secret-scan` | PASS — 822 tracked text files, 13 reviewed hash-only allowlisted matches, zero new rule hits *(measured pre-staging; see boundary note below)* |
| `make lint` | ruff clean; 56 files format-clean; import-linter **7 kept, 0 broken** |
| `make type` | mypy strict: no issues (55 source files) |
| `make test` | **935 passed, 12 skipped**, coverage **93.33%**, committed floor 90 reached |
| `make migration-check` | PASS — 1 migration complies |
| `make docs-validate` | PASS — 14 referenced IDs resolve against 211 authority declarations |

**Secret-scan boundary note.** The scanner discovers files through git tracking. This
document is the single new tracked text file of the close-out, so the post-staging,
pre-commit scan is required to report exactly **823 files, 13 allowlisted, zero new
hits**; the close-out may not be committed unless that staged-state scan passes. The
staged-state result is recorded in the staging verification output.

## C. Per-task evidence, separated by class

Four evidence classes are kept strictly separate:

1. **Committed implementation evidence** — code/config in the commits above.
2. **Local/offline command evidence** — real commands run on this machine, real exit codes.
3. **Workflow structural evidence** — machine-parsed assertions about `ci.yml` content.
4. **Live GitHub Actions evidence — none exists.** No run, green or red, has ever been
   observed. Nothing of this class is claimed anywhere in Phase 0.5.

### 0.5.1 `[x]` — CI workflow authored ✅ (evidence boundary: authoring + local validation only)

- *Committed:* `.github/workflows/ci.yml` (`8a14277`, hardened `95f124d`): parallel jobs
  `gates` (locked uv install verified by `uv lock --check`; secret-scan, lint, type, full
  test with coverage floor, migration-check, docs-validate) and `migration-postgres`
  (service container `postgres:16.4` — the exact committed docker-compose image; the only
  service any gate exercises — health-gated by `pg_isready`, disposable non-secret
  job-scoped credentials, `make migration-test` as the sole live-database route).
- *Local command:* every command the workflow runs passes locally (see B).
- *Structural:* quoted string `on` trigger key; triggers exactly `pull_request` +
  push-to-`main`; no `pull_request_target`; top-level `permissions: contents: read` only;
  no job-level permissions, no id-token, no secret references; checkout
  `persist-credentials: false` in both jobs; GitHub-owned actions only, by reviewed
  MUTABLE major-version tags (immutable SHA verification remains unproven offline);
  per-job timeouts; concurrency cancel-in-progress; no deploy/publish/artifact-upload.
- *Live:* none — belongs to 0.5.5.

### 0.5.2 `[x]` — docs validation implemented ✅

- *Committed:* `tools/docs_validation.py` (`d5d7712`), stdlib-only, fail-closed
  (unresolved ID, malformed/duplicate declarations, unreadable roots/files, vacuous
  discovery), CWD-independent; Makefile `docs-validate` target repaired; 14 dedicated
  unit tests.
- *Local command:* gate PASS (B). Fail-closed proven at P2 with planted unresolved-ID and
  scratch-tree malformed/duplicate probes, trap-cleaned, no residue.

### 0.5.3 `[~]` — frontend skeleton ❌ PARTIAL/BLOCKED — see A. No frontend file exists;
`pnpm-lock.yaml` (also cited by E-3) does not exist and was not faked.

### 0.5.4 `[~]` — fail-closed enforcement — command-level proven; CI-level unproven

- *Committed:* `tools/secret_scan.py` + 22 tests + Makefile `secret-scan` target + the
  workflow step (`95f124d`). Scanner: tracked-text discovery via git; rules R1 (private
  key blocks), R2 (credential-bearing URLs), R3 (well-known token prefixes), R4 (literal
  password/secret assignments), R5 (committed environment-file names — content never
  read, `.env.example` included); hardened traversal (lstat, symlink/non-regular
  rejection, outside-root rejection); unclassified/unreadable/undecodable/vacuous all
  fail closed; diagnostics redact matched values; 13 reviewed pre-existing non-secret
  fixtures allowlisted by exact path + rule + SHA-256 digest + justification (never the
  token text), each required to match its exact declared count.
- *Local command (the probes, trap-cleaned EXIT/INT/TERM/HUP, byte-verified restores,
  zero residue):*
  - boundary: a planted `app.core` import of `app.api` made `make lint` exit 2 with
    import-linter naming **"Core does not depend on domain/services/api"** BROKEN — the
    exact committed contract (`backend/pyproject.toml`, `[tool.importlinter]`);
  - type: a planted incompatible return type made `make type` exit 2 with the real mypy
    error in `app/core/clock.py`;
  - secret: a planted token staged into a temporary ALTERNATE git index
    (`GIT_INDEX_FILE`; the real index proven byte-identical before/after) made
    `make secret-scan` exit 2 naming the probe file under rule R3 with the token
    redacted.
- *Structural:* the gates job invokes `make secret-scan` after the locked install and
  before lint/type/test (line-order proven from the staged blob).
- *Live:* **none.** A genuine GitHub Actions negative run is absent (blocked: network).
  This is why the mark is `[~]`, not `[x]`.

### 0.5.5 `[~]` — live CI green ❌ blocked: network. Nothing run, nothing claimed.

### 0.5.6 `[~]` — GAP-001 evidence recorded; Stage-1 proof incomplete — see D.

## D. GAP-001 disposition

**The frozen GAP-001 record remains unchanged. Phase 0.5 records implementation
evidence and current disposition in the live verification layer.**

Frozen record (untouched): `21_AUDIT_MIGRATION/STAGE17/IMPLEMENTATION_GAP_REGISTER.md`
and `.csv` (GAP-001: "Create executable monorepo, dependency locks, local dev
environment, CI."), and `21_AUDIT_MIGRATION/STAGE17/AUDIT_FINDINGS_REGISTER.md`/`.json`
(`ST17-GAP-001`, status OPEN).

Disposition against the frozen resolution components:

| Component | Evidence | Status |
|---|---|---|
| Executable monorepo | Backend executes with all gates green; frontend half absent (0.5.3 `[~]`) | Partial |
| Dependency locks | `backend/uv.lock` committed, provenance-verified, SHA-256 stable since Phase 0.2; `pnpm-lock.yaml` does not exist | Partial |
| Local dev environment | Make targets + docker-compose stack, verified in Phases 0.2–0.4 | Evidence-backed |
| CI | Workflow authored, structurally and locally validated; live execution unproven | Partial |

**GAP-001 is NOT closed.** E-6 remains `[ ]` (unchanged). Closure requires at minimum
0.5.3 and 0.5.5 resolution plus the live-CI evidence chain.

## E. Observations recorded honestly

- **Boundary-probe iteration.** The first probe text failed `make lint` at
  `ruff format --check` before import-linter ran — a genuine fail-closed result, but not
  a demonstration of the boundary contract. The planted text was corrected (format-clean)
  and the contract breakage was then demonstrated by name. Both behaviors are fail-closed;
  only the second is the 0.5.4 boundary evidence.
- **Git identity.** All four Phase 0.5 commits carry an auto-derived local identity;
  no repository or global identity is configured. Reported at each commit; deliberately
  not altered without instruction.
- **0.5.4 disposition reasoning.** Command-level proof + structural invocation is strong
  but is not CI behavior. The `[~]` mark preserves the distinction; the upgrade event is
  one observed live negative run (shared with 0.5.5's unblock).

## F. Not run in this phase — nothing claimed

- No GitHub Actions run (green or negative) — network-blocked.
- No frontend gate of any kind — no frontend exists.
- No live-PostgreSQL migration re-run during Phase 0.5 — the Phase 0.3/0.4 recorded
  evidence stands unchanged; the CI migration job has never executed on GitHub's runner.

## G. Status

**Phase 0.5: PARTIAL / BLOCKED** — 0.5.1 `[x]` · 0.5.2 `[x]` · 0.5.3 `[~]` ·
0.5.4 `[~]` · 0.5.5 `[~]` · 0.5.6 `[~]`. Exit criteria E-1 through E-7 unchanged and
open. **Phase 0.5 is not accepted. Milestone 0 is not accepted and not exited** (E-1
unmet at minimum while 0.4.4 and the 0.5.3/0.5.4/0.5.5 blockers remain `[~]`; all
live-CI-dependent exit evidence is unavailable). No Phase 0.4, Phase 0.5, or Milestone 0
acceptance tag exists or may be created. Milestone 1 has not begun.
