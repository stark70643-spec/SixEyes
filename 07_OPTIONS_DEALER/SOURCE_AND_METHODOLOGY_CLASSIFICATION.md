# Options Source and Methodology Classification

**Document ID:** `SIXEYES-OPT-SOURCE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Options analytics vary materially by provider, model, sign convention, exercise assumptions, rates, time-to-expiry, and dealer-position assumptions.

SixEyes must preserve these differences rather than present all numbers as interchangeable.

---

## 2. Source classes

### RAW_PROVIDER

Direct provider fields:

- bid,
- ask,
- last,
- trade price,
- volume,
- open interest,
- strike,
- expiration,
- option type,
- exchange symbol,
- settlement,
- provider timestamp.

### PROVIDER_DERIVED

Provider-calculated:

- implied volatility,
- Delta,
- Gamma,
- Vega,
- Theta,
- Vanna,
- Charm,
- GEX,
- DEX,
- dealer levels,
- flow labels,
- positioning estimates.

### SIXEYES_DERIVED

SixEyes-calculated from validated inputs using a named methodology.

### SIXEYES_HEURISTIC

A threshold or rule-based interpretation such as:

- call wall,
- put wall,
- volatility trigger,
- high-Gamma zone,
- 0DTE pressure zone.

### MODEL_OUTPUT

Statistical or machine-learning output.

### HUMAN_CONFIRMED

User-confirmed correction or methodology setting.

---

## 3. Methodology record

```text
methodology_id
name
version
analytic_family
source_class
model_family
exercise_style
settlement_style
underlying_reference
discounting_convention
rate_source
dividend_or_carry_assumption
time_basis
volatility_unit
greek_units
exposure_units
sign_convention
dealer_position_assumption
aggregation_scope
calibration_dataset
effective_from
effective_to
verification_state
source_references
```

---

## 4. Black-76 candidate use

For options on futures, Black-76 is the default SixEyes candidate model for internally derived European-style analytics when the contract and exercise assumptions permit it.

It is not automatically valid for every listed option.

The Option Contract Registry must determine:

- underlying futures contract,
- exercise style,
- settlement style,
- expiration convention,
- time-to-expiry,
- whether the selected model is permitted.

---

## 5. Provider comparison

Two provider values may be compared only when SixEyes can reconcile:

- contract identity,
- expiration timestamp,
- underlying reference,
- rate and carry assumptions,
- volatility units,
- Greek units,
- sign convention,
- dealer-position assumption,
- aggregation scope,
- freshness.

Otherwise the result is a methodology conflict, not a simple numerical disagreement.

---

## 6. Unqualified terminology prohibition

The terminal must not show labels such as:

```text
Dealer GEX
Dealer Delta
Dealer Long Gamma
Dealer Short Gamma
```

without showing or linking to:

- methodology,
- source,
- sign convention,
- dealer assumption,
- timestamp,
- confidence.

---

## 7. Human-readable methodology badges

Examples:

```text
PROVIDER-DERIVED
SIXEYES BLACK-76
OI-SCENARIO ASSUMPTION
CUSTOMER-LONG / DEALER-SHORT
SOURCE SIGN INVERTED
STALE OI
PARTIAL CHAIN
```
