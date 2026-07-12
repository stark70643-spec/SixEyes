# Dealer Position Assumption Framework

**Document ID:** `SIXEYES-OPT-DEALER-ASSUMPTION-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Core truth

Open interest does not reveal whether dealers are long or short a specific option position.

Dealer positioning is inferred, provider-derived, modeled, or scenario-based.

---

## 2. Assumption classes

```text
UNKNOWN
PROVIDER_INFERRED
CUSTOMER_LONG_DEALER_SHORT
CUSTOMER_SHORT_DEALER_LONG
CALLS_CUSTOMER_LONG_PUTS_CUSTOMER_LONG
CALLS_CUSTOMER_LONG_PUTS_CUSTOMER_SHORT
BALANCED
FLOW_INFERRED
HISTORICALLY_CALIBRATED
CUSTOM_SCENARIO
```

---

## 3. Scenario requirement

Every signed dealer assessment stores:

- assumption class,
- source,
- confidence,
- methodology,
- calibration period,
- instrument,
- expiration scope,
- strike scope,
- invalidation conditions.

---

## 4. Multi-scenario output

When dealer sign is uncertain, SixEyes should calculate multiple scenarios.

Example:

```text
Scenario A: customer long / dealer short
Scenario B: customer short / dealer long
Scenario C: provider-inferred sign
Scenario D: unsigned exposure only
```

The terminal shows scenario dispersion.

---

## 5. Confidence

Dealer-position confidence is separate from exposure-calculation confidence.

A perfectly calculated unsigned Gamma exposure may still have low dealer-sign confidence.

---

## 6. Flow inference limits

Trade-side and opening/closing inference may improve dealer assumptions, but:

- trade aggressor is not participant identity,
- volume does not prove position opening,
- OI updates may be delayed,
- multi-leg trades complicate classification,
- exchange reporting may be incomplete.

---

## 7. Prohibition

SixEyes must not present a scenario assumption as verified dealer inventory.
