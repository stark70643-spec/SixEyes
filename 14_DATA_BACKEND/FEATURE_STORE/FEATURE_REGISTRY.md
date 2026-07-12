# SixEyes Feature Registry

**Document ID:** `SIXEYES-FEATURE-REGISTRY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

The Feature Registry is the authoritative catalog of measurable and derived market features.

## Feature record

```text
feature_id
name
description
feature_family
feature_type
formula_id
formula_version
input_event_types
input_features
instrument_scope
timeframe
session_scope
lookback
warmup
output_type
output_unit
expected_range
missing_data_policy
stale_data_policy
quality_requirements
calibration_version
owner
status
effective_from
effective_to
```

## Feature types

```text
MEASURED
DERIVED
HEURISTIC
MODEL_OUTPUT
PROVIDER_DERIVED
COMPOSITE
```

These types must remain visible downstream.

A heuristic or provider-derived value cannot be presented as direct market fact.

## Feature families

- Price
- Return
- Trend
- Momentum
- Volatility
- Volume
- Order flow
- Liquidity
- Market structure
- Session
- Options
- Dealer
- News
- Data quality
- Account/risk
- Signal quality
- Alpha/edge

## Feature status

```text
DRAFT
VALIDATING
ACTIVE
DEPRECATED
DISABLED
EXPERIMENTAL
```

Only ACTIVE features may enter production Signal logic.

## Lineage

Every feature value stores:

- feature ID/version,
- source event IDs or dataset partition,
- calculation time,
- event time,
- input quality,
- output quality,
- formula version,
- compiler version.

## Missing data

A feature must define one of:

```text
FAIL
RETURN_NULL
RETURN_UNKNOWN_STATE
FORWARD_FILL_WITH_LIMIT
SKIP_WINDOW
```

Forward fill is prohibited unless explicitly justified and bounded.

## Staleness

Every live feature defines a maximum age.

Stale features cannot silently remain valid.
