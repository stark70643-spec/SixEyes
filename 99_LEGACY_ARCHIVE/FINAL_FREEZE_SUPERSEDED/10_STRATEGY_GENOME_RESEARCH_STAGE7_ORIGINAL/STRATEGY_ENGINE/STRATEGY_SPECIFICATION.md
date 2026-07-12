# Strategy Specification Contract

**Document ID:** `SIXEYES-STRATEGY-SPEC-001-LEGACY-736A50E6`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Required fields

```text
strategy_id
name
strategy_family
strategy_version
description
instrument_scope
contract_scope
timeframe_scope
session_scope
required_capabilities
required_features
required_feature_versions
required_mip_artifacts
options_policy
news_policy
account_compatibility
entry_logic
stop_logic
target_logic
expiry_logic
invalidation_logic
degraded_mode_policy
parameter_schema
default_parameters
parameter_bounds
known_failure_modes
formula_versions
calendar_requirements
minimum_data_quality
minimum_sample_requirements
owner
status
created_at
effective_from
effective_to
supersedes_strategy_id
```

## Strategy status

```text
DRAFT
RESEARCH
VALIDATING
VAULTED
PRODUCTION_ELIGIBLE
ACTIVE
DEGRADED
PAUSED
RETIRED
QUARANTINED
ARCHIVED
```

## Parameter classes

```text
STRUCTURAL
THRESHOLD
LOOKBACK
SESSION
RISK_SHAPING
OPTIONS
NEWS
QUALITY
EXPIRY
```

## Entry logic

Entry logic must identify:

- setup predicate,
- direction,
- entry zone,
- maximum chase,
- entry window,
- required confirmation,
- opposing evidence tolerance.

## Stop logic

Stop logic must identify:

- structural invalidation,
- calculated price,
- tick alignment,
- minimum and maximum distance,
- instrument-specific constraints,
- reason.

## Target logic

SixEyes supports:

```text
TP1 = 1:1
TP2 = 1:2
```

The strategy may propose target placement only when actual price structure supports the required reward-to-risk.

## Expiry logic

Expiry may be triggered by:

- time,
- session,
- price movement,
- structure invalidation,
- news window,
- provider/data degradation,
- options-state change,
- loss of required evidence.

## Known failure modes

A Strategy Specification is incomplete without explicit failure modes.
