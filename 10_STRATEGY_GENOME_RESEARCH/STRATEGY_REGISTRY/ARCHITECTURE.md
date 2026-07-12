# Strategy Registry Architecture

**Document ID:** `SIXEYES-STRATEGY-REGISTRY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Strategy Specification

Every Strategy defines:

```text
strategy_id
name
description
market
instruments
strategy_family
setup_family
thesis
expected_edge
time_horizon
sessions
regime_requirements
required_capabilities
optional_capabilities
entry_logic
stop_logic
target_logic
expiry_logic
invalidation_logic
position_sizing_interface
news_policy
options_policy
account_compatibility
feature_dependencies
parameter_schema
hard_constraints
known_failure_modes
research_status
production_status
owner
version
created_at
```

## Strategy families

Candidate categories:

```text
MOMENTUM
MEAN_REVERSION
BREAKOUT
LIQUIDITY_SWEEP
TREND_FOLLOWING
VOLATILITY_EXPANSION
VOLATILITY_COMPRESSION
EVENT_DRIVEN
OPTIONS_ALIGNED
ORDER_FLOW
MARKET_STRUCTURE
HYBRID
```

## Status

Research:

```text
IDEA
SPECIFIED
ENCODED
CAMPAIGN_READY
RESEARCHING
VALIDATED
REJECTED
ARCHIVED
```

Production:

```text
NOT_ELIGIBLE
PROMOTION_CANDIDATE
SHADOW
LIMITED
ACTIVE
DEGRADED
QUARANTINED
RETIRED
```

## Eligibility

A Strategy becomes Campaign-ready only when:

- thesis is explicit,
- parameter schema exists,
- entry/stop/target semantics are testable,
- data dependencies are declared,
- failure modes are declared,
- leakage controls are defined,
- cost/slippage assumptions are defined,
- Account and News compatibility are defined.

## Immutability

An approved Strategy version is immutable.

Changes create a new version.

Genomes always reference exact Strategy version.
