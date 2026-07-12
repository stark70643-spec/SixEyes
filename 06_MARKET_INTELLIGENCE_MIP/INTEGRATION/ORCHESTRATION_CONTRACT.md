# MIP Orchestration Contract

**Document ID:** `SIXEYES-MIP-ORCHESTRATION-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Inputs

- canonical market events,
- Instrument Registry,
- exchange/session calendar,
- Market Memory,
- MarketDNA,
- institutional evidence,
- options/dealer evidence,
- News Intelligence,
- provider/model health,
- Historical Data quality,
- runtime directives.

## Outputs

```text
MarketState
MarketContext
MIPContextPackage
MIPConflictRecord
MIPHealthSummary
MIPExplanation
```

## Processing states

```text
REQUESTED
ASSEMBLING
WAITING_FOR_REQUIRED_EVIDENCE
VALIDATING
CONFLICTED
READY
READY_WITH_WARNINGS
BLOCKED
EXPIRED
ARCHIVED
```

## Rules

- required evidence is explicit by Strategy and environment,
- optional evidence cannot compensate for failed critical evidence,
- source/provider names never appear in consumer interfaces when a capability contract exists,
- a fallback route changes health, provenance, and confidence ceiling,
- deterministic calculations remain reproducible,
- AI summaries are optional and labeled,
- retries are idempotent,
- every package has a correlation ID and expiry.
