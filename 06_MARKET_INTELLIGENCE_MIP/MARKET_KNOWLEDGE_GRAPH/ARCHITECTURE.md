# Market Knowledge Graph Architecture

**Document ID:** `SIXEYES-MIP-KG-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

The Market Knowledge Graph links evidence-backed entities and relationships across time.

It supports explanation, retrieval, conflict inspection, lineage, and research.

---

## 2. Entity families

```text
Instrument
Contract
Session
MarketState
MarketContext
MarketDNA
Memory
FailureMemory
NewsEvent
NewsRisk
OptionsState
Provider
Plugin
AIModel
Dataset
Strategy
Genome
Campaign
Signal
Trade
Account
GodDecision
GovernanceDecision
RuntimeState
Formula
Feature
```

---

## 3. Edge families

```text
DERIVED_FROM
SUPPORTED_BY
CONTRADICTED_BY
OCCURRED_DURING
SIMILAR_TO
FOLLOWED_BY
FAILED_UNDER
PRODUCED
USED_PROVIDER
USED_MODEL
USED_FORMULA
USED_DATASET
BLOCKED_BY
EXPIRED_BECAUSE
INVALIDATED_BY
CONFIRMED_AS_TRADE
AFFECTED_BY_NEWS
AFFECTED_BY_OPTIONS
```

---

## 4. Edge evidence

Every edge stores:

```text
edge_id
source_entity_id
target_entity_id
edge_type
effective_from
effective_to
created_at
confidence
verification_state
source_artifact_ids
method
method_version
quality_state
warnings
```

---

## 5. Fact versus inference

Graph records distinguish:

```text
FACT
DERIVED
HEURISTIC
MODEL_INFERENCE
HUMAN_CONFIRMED
```

A graph inference cannot silently become a fact.

---

## 6. Temporal behavior

Edges may be valid only during a time interval.

The graph must answer:

```text
What was believed at time T?
What evidence supported it?
What later evidence contradicted it?
```

---

## 7. Entity resolution

Entity resolution is deterministic where possible.

Ambiguous entity matches remain unresolved or require review.

Provider symbols, contract IDs, strategy IDs, and Signal IDs cannot be fuzzy-merged in production.

---

## 8. Storage technology

The logical graph contract is independent of graph vendor.

Implementation may use:

- relational graph tables,
- graph database,
- hybrid index.

The contract remains authoritative.
