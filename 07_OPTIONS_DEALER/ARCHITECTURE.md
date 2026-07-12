# SixEyes Options and Dealer Intelligence Architecture

**Document ID:** `SIXEYES-OPT-ARCH-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Options and Dealer Intelligence`  
**Primary markets:** `NQ`, `GC`

---

## 1. Purpose

Options and Dealer Intelligence converts options-chain, trade, open-interest, volatility, Greek, and provider-derived dealer analytics into versioned evidence for the Market Intelligence Platform, Signal QA, God Engine, research, and replay.

It supports:

- option contract identity,
- chain normalization,
- implied volatility,
- first- and higher-order Greeks,
- open-interest and volume structure,
- GEX and DEX,
- Vanna and Charm exposure,
- 0DTE and near-expiry risk,
- options flow,
- volatility surface,
- skew and term structure,
- dealer levels,
- options regimes,
- historical and replay analysis.

---

## 2. Permanent boundaries

Options and Dealer Intelligence does not:

- place or route orders,
- create a Trade,
- approve a Trade,
- override Account or Risk blocks,
- treat open interest as direct proof of dealer positioning,
- treat provider methodology as universal fact,
- convert missing data to zero,
- hide stale options data,
- claim that any exposure formula is universal without a methodology version.

---

## 3. Canonical intelligence chain

```text
Provider-native options data
→ Adapter envelope
→ Option Contract Registry
→ Chain normalization
→ Quote/trade/OI validation
→ Volatility and Greek classification
→ Exposure normalization
→ Dealer-position scenario analysis
→ Dealer levels and options regimes
→ MIP evidence
```

---

## 4. Input families

```text
OPTION_CONTRACT
OPTION_QUOTE
OPTION_TRADE
OPTION_CHAIN_SNAPSHOT
OPEN_INTEREST
VOLUME
SETTLEMENT
IMPLIED_VOLATILITY
GREEKS
VOLATILITY_SURFACE
SKEW
TERM_STRUCTURE
PROVIDER_GEX
PROVIDER_DEALER_LEVELS
PROVIDER_FLOW_ANALYTICS
```

---

## 5. Output families

```text
NormalizedOptionContract
NormalizedOptionQuote
NormalizedOptionTrade
OptionChainSnapshot
OptionAnalyticsSnapshot
ExposureSurface
DealerScenarioAssessment
DealerLevelSet
OptionsRegime
OptionsRiskWindow
OptionsEvidenceEnvelope
```

---

## 6. Source classification

Every field is labeled as one of:

```text
RAW_PROVIDER
PROVIDER_DERIVED
SIXEYES_DERIVED
SIXEYES_HEURISTIC
MODEL_OUTPUT
HUMAN_CONFIRMED
UNAVAILABLE
```

A provider-derived value never silently becomes a SixEyes-derived value.

---

## 7. Methodology rule

Every analytic value stores:

- source,
- formula or provider methodology ID,
- methodology version,
- model family,
- unit,
- sign convention,
- dealer-position assumption,
- underlying reference,
- timestamp,
- freshness,
- quality,
- confidence,
- warnings.

---

## 8. Missing-data rule

Missing options data remains missing.

Examples:

```text
options_state = UNAVAILABLE
gex = null
dex = null
vanna_exposure = null
charm_exposure = null
```

No missing exposure becomes zero unless the source explicitly reports a valid zero.

---

## 9. Certification

Options artifacts may be:

```text
DRAFT
VALIDATING
CERTIFIED
CERTIFIED_WITH_WARNINGS
DEGRADED
REJECTED
STALE
EXPIRED
ARCHIVED
```

Only certified artifacts may enter production Signal logic.

A strategy may permit an explicitly degraded options state, but the strategy contract must say so.

---

## 10. Provider independence

MenthorQ, dxFeed, Rithmic, exchange feeds, or any future provider are adapters.

Domain consumers request capabilities such as:

```text
OPTIONS_CHAIN
GREEKS
OPEN_INTEREST
GEX
VOLATILITY_SURFACE
DEALER_LEVELS
OPTIONS_FLOW
```

They do not depend directly on provider names.
