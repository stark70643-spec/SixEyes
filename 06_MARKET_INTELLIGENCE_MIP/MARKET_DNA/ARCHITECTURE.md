# MarketDNA Engine Architecture

**Document ID:** `SIXEYES-MIP-DNA-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

MarketDNA creates a versioned structural signature of market conditions.

MarketDNA is not Strategy Genome DNA.

```text
MarketDNA
= market-condition fingerprint

StrategyGenome DNA
= strategy-parameter and behavior representation
```

---

## 2. Signature families

- price structure,
- volatility,
- volume,
- order flow,
- liquidity,
- session,
- options/dealer,
- news,
- data quality,
- provider health,
- temporal transition.

---

## 3. MarketDNA record

```text
market_dna_id
instrument
contract_id
event_time
window_start
window_end
dna_version
feature_schema_version
normalization_version
distance_metric_version
signature_vector_reference
categorical_signature
quality_state
confidence
missing_dimensions
source_market_state_id
source_market_context_id
source_dataset_ids
created_at
```

---

## 4. Similarity

Every similarity result stores:

```text
query_dna_id
candidate_dna_id
distance
similarity
distance_metric
metric_version
dimension_coverage
quality_adjustment
confidence
```

---

## 5. Distance metrics

A metric may be:

- Euclidean,
- cosine,
- Mahalanobis,
- mixed numeric/categorical,
- learned metric.

The metric must be versioned and calibrated.

No metric is assumed universally correct.

---

## 6. Missing dimensions

Missing options or news dimensions do not silently become zero.

They remain missing and reduce dimension coverage.

---

## 7. Clustering

Cluster outputs are model-derived.

They store:

- algorithm,
- parameters,
- training dataset,
- version,
- stability metrics,
- cluster label,
- uncertainty.

A cluster label is not direct market fact.

---

## 8. Use

MarketDNA supports:

- historical analogy,
- Memory retrieval,
- failure recall,
- strategy eligibility,
- regime comparison,
- institutional synthesis.

It does not approve Trades.
