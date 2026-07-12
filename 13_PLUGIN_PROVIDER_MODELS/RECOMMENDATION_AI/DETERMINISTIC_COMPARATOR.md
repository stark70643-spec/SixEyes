# Deterministic Plugin and Model Comparator

Candidate comparison dimensions:

```text
capability_fit
market_coverage
quality
freshness
latency
historical_depth
methodology_transparency
health
supportability
integration_complexity
security
privacy
licensing_fit
storage_rights
replay_fit
verified_cost
unknown_cost
vendor_lock_in
fallback_compatibility
```

Hard requirements filter candidates first.

Weighted scoring ranks only eligible candidates.

Unknown data:

- reduces confidence,
- appears in `unknowns`,
- cannot receive a favorable default.

The AI summarizer cannot alter ranking.
