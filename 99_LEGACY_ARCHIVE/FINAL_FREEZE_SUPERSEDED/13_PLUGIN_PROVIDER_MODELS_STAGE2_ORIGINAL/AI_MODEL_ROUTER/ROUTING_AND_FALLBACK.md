# AI Model Routing and Fallback

**Document ID:** `SIXEYES-ROUTER-AI-001-LEGACY-8A040B82`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Routing inputs

```text
capability
privacy_classification
structured_output_schema
latency_class
cost_class
context_size
tool_requirement
free_tier_allowed
local_only
```

## Routing outputs

```text
selected_provider
selected_model
routing_policy_version
fallback_chain
reason
health_reference
quota_reference
cost_estimate
```

## Rules

- Safety-sensitive tasks require structured output validation.
- AI failure cannot bypass deterministic logic.
- Free-tier models are limited to approved roles.
- Credential plaintext is never included.
- Fallback is explicit and auditable.
- Deprecated models are removed through versioned policy changes.
- Model output is treated as advisory unless a domain contract explicitly says otherwise.

## Funded-rule AI

The Funded Account Rules AI may:

- retrieve public rules,
- extract structured fields,
- show sources/date/confidence,
- flag conflicts.

It may not:

- activate a rule profile,
- silently change an active profile,
- access broker credentials,
- approve a Trade.
