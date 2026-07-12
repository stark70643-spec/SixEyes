# Market Memory Engine Architecture

**Document ID:** `SIXEYES-MIP-MEMORY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Market Memory stores reusable historical patterns, context, outcomes, and evidence so current conditions can be compared with prior conditions.

Market Memory is not the raw Historical Data archive.

It stores references and derived memory artifacts linked back to immutable datasets.

---

## 2. Memory families

```text
STATE_MEMORY
CONTEXT_MEMORY
SESSION_MEMORY
EVENT_MEMORY
NEWS_REACTION_MEMORY
OPTIONS_REACTION_MEMORY
SIGNAL_OUTCOME_MEMORY
TRADE_OUTCOME_MEMORY
REGIME_MEMORY
PROVIDER_QUALITY_MEMORY
```

Signal outcome and Trade outcome memory remain separate.

---

## 3. Memory record

```text
memory_id
memory_type
instrument
contract_policy
effective_start
effective_end
source_dataset_ids
source_artifact_ids
feature_vector_reference
summary
conditions
outcomes
confidence
quality_state
sample_size
similarity_method
embedding_model_version
retention_class
created_at
updated_at
```

---

## 4. Storage

A memory may use:

- relational metadata,
- vector embedding,
- object-storage artifact,
- graph relationships.

The relational record remains the authoritative index.

---

## 5. Retrieval

Retrieval may combine:

- exact filters,
- time/session filters,
- regime filters,
- vector similarity,
- MarketDNA similarity,
- graph traversal.

Every result returns:

- similarity score,
- method,
- version,
- source count,
- quality,
- warnings,
- outcome distribution,
- failure frequency.

---

## 6. Embedding governance

Embedding models are versioned.

A change of embedding model creates a new embedding generation.

Old embeddings remain addressable for reproducibility.

---

## 7. Memory compression

Compression may summarize redundant memories, but it must preserve:

- source references,
- outcome distribution,
- failure cases,
- uncertainty,
- version.

Compression cannot delete rare but critical failures merely because they are uncommon.

---

## 8. Learning boundary

Memory retrieval informs evidence.

It does not activate a Signal or create a Trade.
