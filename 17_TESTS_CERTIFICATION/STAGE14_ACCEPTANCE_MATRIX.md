# Canonical Document Construction — Stage 14 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE14-001`  
**Status:** `FROZEN — RC1`
## Architecture

- [ ] Historical Data Manager and Creator remain separate.
- [ ] Raw, normalized, validated, derived, compiled, and replay layers remain separate.
- [ ] Provider history and SixEyes live capture remain distinct source classes.
- [ ] Continuous contracts remain derived from actual contracts.
- [ ] Historical Data Management cannot approve Signals or create Trades.

## Manager

- [ ] Imports are idempotent.
- [ ] Dataset catalog includes quality, rights, lineage, and readiness.
- [ ] Provider comparison excludes credentials.
- [ ] Contract-roll policies are versioned.
- [ ] Dataset request cannot bypass rights verification.

## Creator

- [ ] Capture is at-least-once with deterministic deduplication.
- [ ] Critical events receive highest capture priority.
- [ ] Backpressure exposes queue depth and loss risk.
- [ ] Data loss produces explicit loss record.
- [ ] Restart verifies and quarantines incomplete partitions.
- [ ] Emergency minimum capture preserves Signal/Trade/Account/Risk/God state.

## Canonical datasets

- [ ] NQ/GC actual contracts are primary identity.
- [ ] Market, options, News, intelligence, Signal, Trade, Account/Risk, Governance, and reference families are covered.
- [ ] Raw options evidence remains separate from provider-derived analytics.
- [ ] Theoretical Signal outcome remains separate from actual Trade outcome.
- [ ] Publication, first-seen, ingestion, and decision times remain separate.

## Manifests and checksums

- [ ] Every dataset has a sealed manifest.
- [ ] Every partition has a checksum.
- [ ] Dataset checksum is deterministic.
- [ ] Sealed manifest is immutable.
- [ ] Partition list and checksum map match.
- [ ] Storage URI is not treated as identity.

## Quality and repair

- [ ] Critical quality failure prevents READY.
- [ ] Unknown quality is not PASS.
- [ ] Gaps are interval-level and explicit.
- [ ] Missing ticks/DOM/options/News/Signal/Trade events are never fabricated.
- [ ] Repair preserves original and replacement lineage.
- [ ] Warnings propagate to replay and research.

## Compaction and retention

- [ ] Compaction preserves records under NONE dedup policy.
- [ ] Failed compaction leaves source partitions authoritative.
- [ ] Input partitions remain in lineage.
- [ ] Archive does not imply delete.
- [ ] Legal deletion updates manifests and preserves permitted tombstones.
- [ ] Rights and retention are evaluated per artifact.

## Replay

- [ ] Replay uses actual contracts and exact manifests.
- [ ] Replay cannot see an event before historical first-seen time.
- [ ] Later corrections, fills, Signal outcomes, and model responses remain hidden until available.
- [ ] Rights and readiness are checked.
- [ ] Bundle checksum is sealed.
- [ ] AI-dependent features use fixtures or are disabled.

## Security and isolation

- [ ] User-scoped Account, Trade, and journal data remain isolated.
- [ ] Credentials never enter historical datasets.
- [ ] Restricted provider data is not exported.
- [ ] Deletion and retention actions are audited.
