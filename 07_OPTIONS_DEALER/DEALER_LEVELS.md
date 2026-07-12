# Dealer Levels Architecture

**Document ID:** `SIXEYES-OPT-DEALER-LEVELS-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Level families

```text
CALL_WALL
PUT_WALL
GAMMA_PEAK
GAMMA_TROUGH
GAMMA_FLIP
VOLATILITY_TRIGGER
VANNA_PIVOT
CHARM_PIVOT
MAX_OPEN_INTEREST
MAX_VOLUME
SKEW_INFLECTION
PROVIDER_LEVEL
CUSTOM_LEVEL
```

## Level record

```text
dealer_level_id
level_type
price
instrument
underlying_contract_id
valuation_timestamp
expiration_scope
methodology_id
methodology_version
source_class
dealer_assumption
strength
confidence
quality_state
freshness_state
chain_completeness
supporting_contracts
warnings
fresh_until
```

## Methodology

A level may be:

- direct provider level,
- maximum exposure strike,
- exposure sign-change point,
- interpolated scenario crossing,
- heuristic concentration level,
- model output.

The method must be explicit.

## Gamma flip

A Gamma flip is methodology-dependent.

It may represent:

```text
underlying price where aggregated signed Gamma changes sign
```

The scenario, interpolation method, chain scope, and volatility/time assumptions are stored.

## Signal use

Dealer levels are evidence.

They may support:

- target placement,
- invalidation context,
- resistance/support context,
- volatility expectation.

They do not independently authorize a Signal.
