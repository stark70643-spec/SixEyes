# Institutional Intelligence Architecture

**Document ID:** `SIXEYES-MIP-INSTITUTIONAL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Institutional Intelligence synthesizes Market State, Context, Memory, Failure Memory, MarketDNA, Knowledge Graph, options/dealer evidence, news, quality, and provider health into a certified assessment.

It answers:

```text
What is the best evidence-backed institutional interpretation?
```

It does not create a Trade.

---

## 2. Inputs

- certified Market State,
- certified Market Context,
- Market Memory recall,
- Failure Memory recall,
- MarketDNA similarity,
- Knowledge Graph evidence,
- options/dealer context,
- News Risk,
- data-quality state,
- provider/plugin/model health,
- regime state,
- session state.

---

## 3. Assessment families

```text
STRUCTURAL
BEHAVIORAL
LIQUIDITY
ORDER_FLOW
VOLATILITY
OPTIONS_DEALER
NEWS_MACRO
HISTORICAL_ANALOGY
FAILURE_RISK
DATA_TRUST
```

---

## 4. Institutional assessment

```text
institutional_assessment_id
instrument
contract_id
event_time
assessment_version
certification_state
overall_confidence
directional_bias
bias_strength
structural_assessment
liquidity_assessment
order_flow_assessment
volatility_assessment
options_assessment
news_assessment
historical_assessment
failure_risk_assessment
data_trust_assessment
supporting_evidence
negative_evidence
conflicts
unresolved_conflicts
missing_capabilities
warnings
fresh_until
source_artifact_ids
```

---

## 5. Directional bias

Allowed:

```text
BULLISH
BEARISH
NEUTRAL
MIXED
UNKNOWN
```

Directional bias is evidence, not permission.

---

## 6. Certification rules

Institutional Intelligence is rejected when:

- Market State is rejected,
- Market Context is stale,
- critical data quality failed,
- critical conflict remains unresolved,
- required provider capability failed,
- source lineage is incomplete.

It may be certified with warnings when optional options or news detail is unavailable, provided the consuming strategy allows degraded operation.

---

## 7. Conflict resolution

Priority may consider:

1. factual measured evidence,
2. source quality,
3. freshness,
4. verified methodology,
5. calibrated reliability,
6. historical performance,
7. model uncertainty.

No single score may hide conflicting evidence.

---

## 8. God Engine boundary

Institutional Intelligence supplies assessment and evidence.

God Engine later governs final Signal activation together with Signal QA, Account, Risk, News, and other constraints.

---

## 9. Explainability

Every assessment must be able to explain:

- primary thesis,
- strongest evidence,
- strongest opposing evidence,
- unresolved conflict,
- missing capability,
- historical analogy,
- known failure match,
- data-health state.
