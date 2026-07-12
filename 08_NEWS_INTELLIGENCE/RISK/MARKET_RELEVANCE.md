# NQ and GC Market Relevance Engine

**Document ID:** `SIXEYES-NEWS-RELEVANCE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Estimate how strongly a News event may affect NQ and GC, without predicting a guaranteed price direction.

## 2. Relevance dimensions

### NQ

- rates and discount-rate sensitivity,
- inflation and labor releases,
- monetary policy,
- systemic technology and semiconductor events,
- broad risk sentiment,
- major cyber/infrastructure outages,
- regulation affecting large technology companies,
- geopolitical shock and liquidity.

### GC

- real-rate and dollar sensitivity,
- monetary policy,
- inflation,
- geopolitical and military risk,
- sovereign/fiscal stress,
- energy and commodity shock,
- central-bank or reserve-related developments,
- market liquidity and safe-haven demand.

These are candidate mappings, not automatic directional claims.

## 3. Relevance output

```text
market_relevance_id
news_cluster_id
instrument
relevance_score
relevance_level
relevance_channels
directional_bias
directional_confidence
expected_volatility
expected_duration
session_sensitivity
supporting_rules
model_reference
quality_state
warnings
created_at
expires_at
```

## 4. Relevance levels

```text
NONE
LOW
MODERATE
HIGH
CRITICAL
UNKNOWN
```

## 5. Directional bias

```text
BULLISH
BEARISH
MIXED
NEUTRAL
UNKNOWN
```

Directional bias is advisory evidence.

## 6. Method hierarchy

- deterministic event mapping,
- historical reaction statistics,
- MIP context,
- model output,
- human-confirmed override.

Every method is versioned.

## 7. Context dependence

The same event may have different relevance depending on:

- current regime,
- positioning,
- session,
- prior expectations,
- release surprise,
- liquidity,
- options/dealer state,
- concurrent events.

## 8. Unknown

Insufficient or conflicting evidence produces UNKNOWN rather than LOW.
