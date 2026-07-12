# AI Model Router

**Document ID:** `SIXEYES-AI-MODEL-ROUTER-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Inputs

- AI role,
- data classification,
- structured-output requirement,
- tool requirement,
- context size,
- latency class,
- cost ceiling,
- free-tier preference,
- privacy and retention policy,
- model health,
- credential state,
- rate-limit state,
- routing policy.

## 2. Hard filters

Reject a model when:

- role unsupported,
- privacy incompatible,
- retention incompatible,
- credential invalid,
- model blocked,
- schema output unsupported where required,
- context insufficient,
- region restriction violated,
- production approval missing.

## 3. Ranking

Candidate factors:

- capability fit,
- structured-output reliability,
- latency,
- cost,
- free-tier availability,
- health,
- rate-limit headroom,
- privacy,
- observed quality,
- fallback compatibility.

## 4. Free-tier preference

Free-tier preference may lower cost for advisory roles.

It cannot override quality, privacy, or reliability requirements.

## 5. Route record

```text
model_route_id
role
primary_model_profile_id
fallback_model_profile_ids
selection_policy_id
data_classification
cost_ceiling
status
last_decision
last_verified_at
```

## 6. Fallback

Fallback use is visible in outputs and audit.

No model route may change deterministic calculations.

## 7. Recommendation AI

The `PLUGIN_RECOMMENDATION` and `MODEL_RECOMMENDATION` roles may use a free-tier model.

If unavailable, deterministic comparison remains available.
