# Drift and Failure Monitoring

**Document ID:** `SIXEYES-RUNTIME-DRIFT-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Drift families

```text
DATA_DISTRIBUTION
FEATURE
CONCEPT
PERFORMANCE
LATENCY
ERROR_RATE
PROVIDER
SCHEMA
MODEL_BEHAVIOR
STRATEGY_BEHAVIOR
COST
NEWS_SOURCE
OPTIONS_METHODOLOGY
ACCOUNT_RULE
```

## Failure families

```text
OUTAGE
PARTIAL_OUTAGE
CORRUPTION
STALE_DATA
SEQUENCE_GAP
AUTHENTICATION
ENTITLEMENT
LICENSE
SECURITY
RESOURCE_EXHAUSTION
DEPENDENCY
MODEL_FAILURE
POLICY_RESOLUTION
UNKNOWN
```

## Drift alert

```text
drift_alert_id
drift_type
scope
metric
baseline_reference
current_reference
observed_change
severity
confidence
state
production_impact
recommended_runtime_action
recommended_research_action
created_at
expires_at
```

## Severity

```text
INFO
LOW
MODERATE
HIGH
CRITICAL
UNKNOWN
```

## Actions

A drift alert may:

- reduce health,
- cap trust,
- trigger caution,
- pause a capability,
- activate a kill switch,
- create an evolution recommendation,
- request review.

It does not silently retrain or replace production models.

## Baseline governance

Baselines are versioned by:

- instrument,
- session,
- regime,
- provider,
- model,
- Strategy,
- date range.

## Recovery

Drift state closes only after:

- metric returns within policy,
- replacement baseline is approved,
- model/Strategy is revalidated,
- source issue is corrected.

## Failure Memory

Material incidents create or update Failure Memory records.
