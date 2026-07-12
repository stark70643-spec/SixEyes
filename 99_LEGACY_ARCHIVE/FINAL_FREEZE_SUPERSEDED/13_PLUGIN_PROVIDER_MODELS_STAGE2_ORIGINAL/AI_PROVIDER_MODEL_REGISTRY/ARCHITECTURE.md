# AI Provider and Model Registry Architecture

**Document ID:** `SIXEYES-AI-REGISTRY-001-LEGACY-2AA890CA`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Purpose

Separate AI provider identity from model capability and role assignment.

## AI provider fields

```text
ai_provider_id
name
status
credential_reference
rate_limit_policy
pricing_status
privacy_classification
health_status
last_verified_at
```

## AI model fields

```text
ai_model_id
provider_id
model_name
model_version
capabilities
context_window
structured_output_support
tool_support
latency_class
cost_class
privacy_classification
status
deprecation_date
last_verified_at
```

## Capabilities

```text
REASONING
FAST
CODING
RESEARCH
SUMMARIZATION
EMBEDDING
VISION
LOCAL
FREE_TIER_RECOMMENDATION
FUNDED_RULES_RESEARCH
NEWS_SUMMARIZATION
```

## Model status

```text
ACTIVE
INACTIVE
DEGRADED
RATE_LIMITED
QUOTA_EXHAUSTED
FALLBACK_ACTIVE
DEPRECATED
UNVERIFIED
DISABLED
```

## Hard rules

- AI models do not receive credentials.
- AI cannot override deterministic rules.
- Free-tier models are isolated to approved low-risk roles.
- Routing changes are versioned and auditable.
- Model output is schema-validated.
- Unknown or invalid output fails closed for safety-sensitive workflows.
