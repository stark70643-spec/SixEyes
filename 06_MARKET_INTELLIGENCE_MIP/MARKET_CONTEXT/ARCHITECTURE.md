# Market Context Layer Architecture

**Document ID:** `SIXEYES-MIP-CONTEXT-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Market Context explains how current Market State relates to broader time, session, structure, options, news, and recent historical behavior.

It answers:

```text
What does the current State mean here and now?
```

---

## 2. Inputs

- current Market State,
- higher/lower timeframe States,
- session history,
- overnight and prior-session references,
- options/dealer evidence,
- News Risk,
- market calendar,
- Market Memory recall,
- Failure Memory recall,
- MarketDNA similarity,
- provider health and data quality.

---

## 3. Context families

### Multi-timeframe

- alignment,
- conflict,
- dominant timeframe,
- lower-timeframe confirmation,
- higher-timeframe invalidation.

### Session

- overnight relationship,
- opening behavior,
- initial balance,
- prior high/low,
- settlement context,
- event-window context.

### Structure

- trend continuation,
- reclaim,
- failed breakout,
- range rotation,
- liquidity sweep,
- compression/expansion transition.

### Options/dealer

- supportive,
- opposing,
- neutral,
- unavailable,
- stale,
- methodology conflict.

### News

- low-risk background,
- pre-event caution,
- active-event block,
- post-event stabilization,
- breaking-news uncertainty.

### Historical analogy

- similar prior conditions,
- expected outcome distribution,
- failure frequency,
- regime dependence,
- sample adequacy.

---

## 4. Context object

```text
market_context_id
market_state_id
instrument
contract_id
event_time
context_version
certification_state
overall_confidence
timeframe_alignment
session_context
structure_context
options_context
news_context
historical_context
memory_references
failure_memory_references
market_dna_references
supporting_evidence
negative_evidence
conflicts
warnings
fresh_until
```

---

## 5. Negative evidence requirement

Every certified Context must list opposing evidence.

An empty negative-evidence list requires an explicit reason such as:

```text
NO_MATERIAL_NEGATIVE_EVIDENCE_FOUND
```

---

## 6. Account separation

Market Context does not include selected Account rules.

Account-aware actionability occurs later.

---

## 7. Staleness

Context becomes stale when any mandatory input exceeds its freshness rule or when Market State materially changes.

A stale Context cannot support an `ACTIVE + TRADABLE` Signal.
