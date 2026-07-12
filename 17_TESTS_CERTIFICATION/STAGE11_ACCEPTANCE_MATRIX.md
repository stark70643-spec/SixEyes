# Canonical Document Construction — Stage 11 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE11-001`  
**Status:** `FROZEN — RC1`
## Source and authority

- [ ] World Monitor is one adapter, not sole authority.
- [ ] Aggregator and original source remain distinct.
- [ ] Source Registry stores rights and health.
- [ ] Unknown rights default to restrictive handling.
- [ ] Critical claims require approved verification policy.
- [ ] Source failure does not convert risk to NONE.

## Ingestion

- [ ] Raw source items are idempotent.
- [ ] Publication, first-seen, and received times remain separate.
- [ ] Unsafe or malformed content is quarantined.
- [ ] Quarantined items cannot affect risk.
- [ ] Correction and retraction lineage is preserved.
- [ ] Raw storage follows source rights.
- [ ] Prompt-injection text is treated as untrusted content.

## Normalization and clustering

- [ ] Facts, claims, and model summaries remain separate.
- [ ] Unknown fields remain unknown.
- [ ] Syndicated copies do not count as independent confirmations.
- [ ] Conservative merge thresholds are used.
- [ ] Corrections and retractions are distinct from new events.
- [ ] Cluster splitting preserves history.

## Market relevance

- [ ] NQ and GC relevance are calculated separately.
- [ ] Relevance does not imply guaranteed direction.
- [ ] Context and regime may alter relevance.
- [ ] Unknown evidence produces UNKNOWN rather than LOW.
- [ ] Method and model versions are recorded.

## Risk

- [ ] Risk levels include UNKNOWN.
- [ ] Account and Strategy prohibitions are hard.
- [ ] Strictest valid News restriction wins.
- [ ] High volatility may coexist with unknown direction.
- [ ] Risk confidence is conservatively bounded.
- [ ] Existing Trades receive warnings only.
- [ ] News cannot auto-close or modify a Trade.

## Scheduled and breaking events

- [ ] Scheduled windows use exact official timezones.
- [ ] Delayed release does not automatically become safe.
- [ ] Prohibited News window can expire an unconsumed Signal.
- [ ] Breaking candidate is distinct from confirmed event.
- [ ] Repeated copies do not create repeated independent alerts.
- [ ] Retractions preserve prior alert history.

## Signal payload

- [ ] Fired Signal includes risk, window, relevance, confidence, verification, conflicts, and action.
- [ ] Aggregator source chain is visible.
- [ ] Plugin/capability failure is visible.
- [ ] UNKNOWN is visually distinct.
- [ ] Exact action impact is shown.

## Replay

- [ ] No source appears before historical first-seen time.
- [ ] Later correction is hidden until historical correction time.
- [ ] Revised release value is not shown at initial release.
- [ ] Current source confidence is not applied retrospectively.
- [ ] Rights restrictions are respected.
- [ ] AI-dependent output uses recorded fixtures.
