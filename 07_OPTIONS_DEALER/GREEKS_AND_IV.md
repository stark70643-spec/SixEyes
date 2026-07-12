# Greeks and Implied Volatility Architecture

**Document ID:** `SIXEYES-OPT-GREEKS-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Define how SixEyes stores, validates, derives, and compares implied volatility and Greeks.

## 2. Greek families

```text
DELTA
GAMMA
VEGA
THETA
RHO
VANNA
CHARM
VOLGA
SPEED
COLOR
```

Only required production Greeks need initial implementation.

## 3. Model candidates

Possible model families include:

```text
BLACK_76
BLACK_SCHOLES
BINOMIAL
FINITE_DIFFERENCE
PROVIDER_NATIVE
CUSTOM_CALIBRATED
```

The model must be compatible with:

- underlying type,
- exercise style,
- settlement,
- rate convention,
- carry convention,
- time-to-expiry.

## 4. Black-76 candidate equations

For futures price `F`, strike `K`, continuously compounded rate `r`, time `T`, volatility `σ`:

```text
d1 = [ln(F / K) + 0.5 σ²T] / (σ√T)
d2 = d1 − σ√T
discount = exp(−rT)
```

Call:

```text
C = discount × [F N(d1) − K N(d2)]
```

Put:

```text
P = discount × [K N(−d2) − F N(−d1)]
```

Candidate first-order Greeks:

```text
Call Delta = discount × N(d1)
Put Delta  = discount × [N(d1) − 1]

Gamma = discount × φ(d1) / [F σ√T]

Vega = discount × F φ(d1) √T
```

Vega unit must state whether it represents a 1.00 volatility change or a 1 percentage-point change.

## 5. IV solver

An IV solver stores:

- observed option price source,
- bid/mid/ask/last selection,
- lower/upper volatility bounds,
- tolerance,
- iteration limit,
- solver method,
- convergence result,
- arbitrage-bound validation,
- model version.

Non-convergence produces `null` IV with an explicit reason.

## 6. Time-to-expiry

Time-to-expiry uses:

- exact expiration timestamp,
- valuation timestamp,
- calendar,
- day-count convention,
- maintenance/closure policy where methodology requires it.

## 7. Unit metadata

Every Greek stores a unit definition.

Examples:

```text
Delta: option-price change per 1.0 futures-price change
Gamma: Delta change per 1.0 futures-price change
Vega: option-price change per 1.00 volatility decimal
Theta: option-price change per declared time unit
Vanna: Delta change per 1.00 volatility decimal
Charm: Delta change per declared time unit
```

## 8. Provider-versus-SixEyes comparison

Provider-derived and SixEyes-derived Greeks remain separate records.

Differences generate:

```text
WITHIN_TOLERANCE
METHODOLOGY_DIFFERENCE
INPUT_DIFFERENCE
STALE_PROVIDER_VALUE
CONTRACT_IDENTITY_CONFLICT
UNRESOLVED
```

## 9. Near-expiry behavior

Near expiry:

- Gamma may become unstable,
- Delta may change rapidly,
- Charm and Theta become highly time-sensitive,
- spread and quote quality may dominate,
- numerical solvers may become unstable.

The artifact must expose near-expiry warnings.
