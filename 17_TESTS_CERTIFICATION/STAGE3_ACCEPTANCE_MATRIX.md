# Canonical Document Construction — Stage 3 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE3-001`  
**Status:** `FROZEN — RC1`
## Architecture

- [ ] Manager and Creator are separate.
- [ ] Provider historical, live-captured, and derived data remain separate.
- [ ] Raw, normalized, validated, compiled, and catalogued stages are explicit.
- [ ] No silent fabrication is permitted.
- [ ] License rights control storage, export, research, and retention.

## Dataset catalog

- [ ] Every dataset has source class, coverage, versions, checksum, quality, rights, and readiness.
- [ ] Superseded datasets remain addressable.
- [ ] READY_WITH_WARNINGS exposes warnings.
- [ ] Failed-quality datasets cannot be READY.

## Creator

- [ ] Capture modes are versioned.
- [ ] Capture is at least once with deterministic deduplication.
- [ ] Backpressure is bounded and observable.
- [ ] Critical Signal/Trade/account events have higher priority.
- [ ] Every loss interval creates a gap record.
- [ ] Restart recovery handles incomplete partitions.

## Quality and repair

- [ ] Critical failures block readiness.
- [ ] Exact duplicate removal is allowed.
- [ ] Tick or DOM fabrication is forbidden.
- [ ] Repair creates a new version and lineage.
- [ ] Mixed-provider repair is disclosed.
- [ ] Original raw data is preserved.

## Jobs and compilers

- [ ] Jobs are idempotent and checkpointed.
- [ ] Bar/session/compiler specifications are versioned.
- [ ] Output includes checksums.
- [ ] Warnings propagate to replay/backtest results.
- [ ] Failed critical quality prevents READY output.

## Replay and backtest

- [ ] Replay reconstructs historical knowledge without future leakage.
- [ ] External AI is fixture-based or disabled.
- [ ] Signal and Trade outcomes remain separate.
- [ ] Roll policy, formulas, quality, source mix, and rights are included.
