# Failure Memory Architecture

**Document ID:** `SIXEYES-FAILURE-MEMORY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

Preserve failed hypotheses, Genomes, market conditions, implementation failures, and production incidents so future research does not repeat them blindly.

## Failure types

```text
THESIS_FAILURE
OVERFIT
DATA_LEAKAGE
DATA_QUALITY
REGIME_DEPENDENCE
PARAMETER_FRAGILITY
COST_FAILURE
SLIPPAGE_FAILURE
PROVIDER_DEPENDENCE
OPTIONS_ASSUMPTION_FAILURE
NEWS_POLICY_FAILURE
ACCOUNT_RULE_FAILURE
RISK_FAILURE
CORRELATION_CROWDING
IMPLEMENTATION_DEFECT
RUNTIME_INCIDENT
SECURITY_OR_LICENSE
UNKNOWN
```

## Failure Memory record

```text
failure_memory_id
failure_type
severity
strategy_ids
genome_ids
campaign_ids
generation_ids
dataset_manifest_ids
market_conditions
trigger
symptoms
root_cause
evidence_ids
impact
resolution
prevention_rules
similarity_features
status
created_at
```

## Status

```text
OPEN
INVESTIGATING
CONFIRMED
RESOLVED
MITIGATED
SUPERSEDED
ARCHIVED
```

## Use

Failure Memory may:

- reject invalid Genome configurations,
- penalize Campaign ranking,
- require additional validation,
- cap promotion confidence,
- trigger revalidation,
- generate research recommendations.

It is not a permanent blacklist.

## Similarity

A future Strategy may be similar but still valid if:

- material differences are documented,
- failure cause is mitigated,
- validation proves robustness.

## No hindsight rewrite

Failure records preserve what was known at the time and later root-cause updates separately.
