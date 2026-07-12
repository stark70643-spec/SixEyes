# Options Regime Engine

**Document ID:** `SIXEYES-OPT-REGIME-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Regime dimensions

```text
GAMMA_REGIME
DELTA_REGIME
VOLATILITY_REGIME
SKEW_REGIME
TERM_STRUCTURE_REGIME
VANNA_REGIME
CHARM_REGIME
FLOW_REGIME
EXPIRY_REGIME
LIQUIDITY_REGIME
DATA_QUALITY_REGIME
```

## Candidate labels

### Gamma

```text
POSITIVE_GAMMA_SCENARIO
NEGATIVE_GAMMA_SCENARIO
MIXED_GAMMA
GAMMA_NEUTRAL
UNKNOWN
```

### Volatility

```text
IV_COMPRESSED
IV_NORMAL
IV_ELEVATED
IV_SHOCK
SURFACE_DISLOCATED
UNKNOWN
```

### Skew

```text
CALL_SKEW
PUT_SKEW
BALANCED
INVERTED
DISLOCATED
UNKNOWN
```

### Expiry

```text
NON_EXPIRY
NEAR_EXPIRY
ZERO_DTE
POST_EXPIRY_TRANSITION
UNKNOWN
```

## Rules

- Regimes are methodology-versioned.
- Signed dealer regimes require a dealer-position assumption.
- Unknown or incomplete dimensions remain UNKNOWN.
- A composite regime stores every component and conflict.
- A provider label remains provider-derived.
- Regime confidence cannot exceed chain quality and methodology confidence.

## MIP integration

The Market State options dimension may include:

- current options regime,
- supporting levels,
- source quality,
- freshness,
- dealer scenario,
- missing dimensions,
- warnings.

It must not hide uncertainty.
