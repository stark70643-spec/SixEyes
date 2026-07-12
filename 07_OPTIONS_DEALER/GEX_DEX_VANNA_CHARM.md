# GEX, DEX, Vanna, and Charm Exposure Architecture

**Document ID:** `SIXEYES-OPT-EXPOSURE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. No universal exposure formula

Exposure calculations vary by provider and user convention.

SixEyes stores multiple named methodologies rather than one unlabeled number.

---

## 2. Required exposure metadata

```text
exposure_id
analytic_type
methodology_id
methodology_version
instrument
underlying_contract_id
valuation_timestamp
underlying_reference_price
aggregation_scope
expiration_scope
strike_scope
dealer_position_assumption
sign_convention
unit
value
quality_state
freshness_state
chain_completeness
source_chain_snapshot_id
warnings
```

---

## 3. Raw open-interest-weighted sensitivity

For option contract `i`:

```text
raw_gamma_exposure_i =
    gamma_i
    × open_interest_i
    × option_contract_multiplier_i
```

This is not yet a signed dealer exposure.

---

## 4. Dollar Gamma for a 1% move

Candidate normalization:

```text
dollar_gamma_1pct_i =
    gamma_i
    × open_interest_i
    × option_contract_multiplier_i
    × reference_price²
    × 0.01
```

The interpretation and units must be shown.

---

## 5. Delta notional

Candidate normalization:

```text
delta_notional_i =
    delta_i
    × open_interest_i
    × option_contract_multiplier_i
    × reference_price
```

---

## 6. Vanna exposure

If Vanna is defined as Delta change per 1.00 volatility decimal:

```text
vanna_exposure_i =
    vanna_i
    × open_interest_i
    × option_contract_multiplier_i
```

A dollar/volatility normalization requires a separate named methodology.

---

## 7. Charm exposure

If Charm is defined as Delta change per declared time unit:

```text
charm_exposure_i =
    charm_i
    × open_interest_i
    × option_contract_multiplier_i
```

The time unit must be explicit.

---

## 8. Dealer sign application

A signed exposure requires a dealer-position assumption.

Example:

```text
signed_exposure_i =
    raw_exposure_i
    × dealer_position_sign_i
```

Where:

```text
dealer_position_sign_i ∈ {−1, +1, UNKNOWN}
```

`UNKNOWN` cannot be coerced to either sign.

---

## 9. Aggregation

Exposure may be aggregated by:

- strike,
- expiration,
- option type,
- moneyness,
- time-to-expiry,
- session,
- full chain.

Aggregated values store completeness and excluded-contract count.

---

## 10. Exposure surface

An exposure surface stores exposure over:

```text
strike × expiration
```

Optional scenario surfaces may also vary:

```text
underlying price
volatility
time
```

Scenario surfaces are model output, not observed fact.

---

## 11. Zero and missing values

A valid calculated zero is distinct from missing.

```text
value = 0
status = VALID_ZERO
```

versus:

```text
value = null
status = UNAVAILABLE
```
