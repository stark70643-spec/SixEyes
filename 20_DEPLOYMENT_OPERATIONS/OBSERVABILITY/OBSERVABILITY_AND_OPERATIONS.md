# Observability and Operations

**Document ID:** `SIXEYES-OBSERVABILITY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Signals

```text
METRICS
LOGS
TRACES
DOMAIN_EVENTS
AUDIT_EVENTS
HEALTH_SNAPSHOTS
SLO_BURN_ALERTS
DATA_QUALITY_ALERTS
```

## Required dimensions

- environment,
- service,
- version,
- capability,
- provider/plugin/model,
- market/instrument,
- actual contract,
- user scope where permitted,
- correlation ID,
- error class.

## Critical dashboards

- source/provider health,
- market-data latency and sequence gaps,
- MIP package latency and expiry,
- News ingestion and verification,
- Signal pipeline and activation blocks,
- Account/Risk service health,
- Trade/PnL processing,
- historical capture queue and data loss,
- God decisions and runtime directives,
- credential and entitlement expiry,
- event-bus lag and dead letters,
- storage, compute, and cost.

## Alerts

Alert on symptoms and user impact, not only process failure.

Critical examples:

- stale required market data,
- capture loss,
- invalid Account rules,
- Risk service unavailable,
- Signal activated without required decision,
- revoked credential still used,
- licensing invalid route selected,
- audit write failure,
- checksum corruption.

## Logging rules

- structured logs,
- no credential plaintext,
- no unnecessary personal data,
- source payload excerpts only when rights permit,
- rate-limited repetitive errors,
- immutable audit separate from diagnostic logs.
