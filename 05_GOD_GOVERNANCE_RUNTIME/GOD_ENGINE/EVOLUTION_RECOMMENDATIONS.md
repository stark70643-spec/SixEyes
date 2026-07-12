# Research Evolution Recommendations

**Document ID:** `SIXEYES-GOD-EVOLUTION-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Use production observations, failures, conflicts, health, and drift to propose research work.

## 2. Recommendation types

```text
NEW_RESEARCH_CAMPAIGN
STRATEGY_REVALIDATION
STRATEGY_RETIREMENT_CANDIDATE
FEATURE_REVIEW
FEATURE_ADDITION
FEATURE_REMOVAL
THRESHOLD_EXPERIMENT
MODEL_RETRAINING_RESEARCH
PROVIDER_COMPARISON
DATA_COVERAGE_EXPANSION
METHODOLOGY_REVIEW
FAILURE_MEMORY_RULE
OPTIONS_ASSUMPTION_REVIEW
NEWS_POLICY_REVIEW
ACCOUNT_COMPATIBILITY_REVIEW
```

## 3. Recommendation record

```text
recommendation_id
recommendation_type
target_scope
hypothesis
evidence_ids
failure_memory_ids
drift_alert_ids
expected_benefit
known_risks
required_dataset_ids
required_campaign
validation_plan
priority
confidence
status
created_at
expires_at
```

## 4. States

```text
PROPOSED
REVIEWING
ACCEPTED_FOR_RESEARCH
REJECTED
CAMPAIGN_CREATED
VALIDATING
COMPLETED
ARCHIVED
```

## 5. Hard boundary

```text
recommendation
→ human review
→ research Campaign
→ validation
→ Governance approval
→ versioned production promotion
```

A recommendation cannot directly change:

- Strategy parameters,
- provider routing,
- model selection,
- News policy,
- Account rules,
- production thresholds,
- live Signal logic.

## 6. AI assistance

AI may draft the hypothesis and summarize supporting evidence.

The deterministic system validates references and required fields.
