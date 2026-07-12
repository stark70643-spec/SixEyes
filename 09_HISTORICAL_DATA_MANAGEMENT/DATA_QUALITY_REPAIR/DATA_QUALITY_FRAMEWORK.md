# Historical Data Quality Framework

**Document ID:** `SIXEYES-HIST-QUALITY-001`  
**Version:** `2.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Quality dimensions

```text
SCHEMA
IDENTITY
TEMPORAL
SEQUENCE
DUPLICATION
COVERAGE
VALUE_VALIDITY
CROSS_FIELD
SESSION_CALENDAR
CONTRACT_CONTINUITY
PROVENANCE
RIGHTS
CHECKSUM
REPLAY_ORDER
```

## Check result

```text
PASS
WARNING
FAIL
NOT_APPLICABLE
UNKNOWN
```

## Critical examples

- corrupt checksum,
- unresolved contract identity,
- impossible negative quantity,
- exit quantity above entry quantity,
- invalid bid/ask relationship beyond policy,
- critical sequence corruption,
- future timestamp leakage,
- missing required lineage,
- invalid rights for requested use.

## Quality score

A score summarizes checks but does not override critical failure.

## Interval-level quality

Quality is stored by affected interval, contract, provider, and field where possible.

## Warnings

Warnings propagate into:

- dataset manifest,
- replay bundle,
- backtest manifest,
- research result,
- Signal/Trade comparison.

## Unknown

Unknown quality is not PASS.
