# Free-Tier Plugin and AI Model Recommendation Engine

**Document ID:** `SIXEYES-RECOMMENDATION-AI-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Recommend plugins, providers, AI models, routes, and future upgrades based on missing capabilities, current health, cost, licensing, and user priorities.

## 2. Components

```text
Deterministic Requirement Analyzer
Deterministic Option Comparator
Recommendation AI Summarizer
Recommendation Registry
User Review Workflow
```

The deterministic comparator remains available without AI.

## 3. Inputs

- required capabilities,
- active routes,
- inactive options,
- provider/model profiles,
- health,
- credential state,
- entitlement and license status,
- cost records,
- user budget,
- privacy preferences,
- deployment preferences,
- latency and historical-data requirements,
- research-only future needs.

## 4. Output

```text
recommendation_id
recommendation_type
target_capability_or_role
current_state
recommended_option_ids
ranking
deterministic_reasons
ai_summary
benefits
drawbacks
cost_impact
license_impact
security_impact
migration_impact
unknowns
confidence
model_route_id
status
created_at
expires_at
```

## 5. Recommendation types

```text
ADD_PLUGIN
ADD_AI_MODEL
ACTIVATE_EXISTING
REPLACE_ROUTE
ADD_FALLBACK
ROTATE_CREDENTIAL
VERIFY_ENTITLEMENT
VERIFY_LICENSE
REDUCE_COST
IMPROVE_RELIABILITY
IMPROVE_PRIVACY
IMPROVE_HISTORICAL_COVERAGE
FUTURE_UPGRADE
NO_CHANGE
```

## 6. Free-tier model

The recommendation summarizer may use an approved free-tier model.

Its status is visible.

If rate-limited or inactive:

- deterministic recommendations continue,
- AI summary is unavailable,
- no false completion is shown.

## 7. Safety boundary

Recommendation AI cannot:

- purchase,
- install,
- activate,
- switch,
- revoke,
- rotate,
- save credentials,
- alter production policies.

## 8. Source grounding

Every claim about cost, capability, licensing, or current availability includes:

- source reference,
- verification status,
- date,
- confidence.

## 9. Future suggestions

A future suggestion may appear when:

- a required capability is missing,
- a better option becomes verified,
- current provider health degrades persistently,
- cost increases materially,
- licensing becomes incompatible,
- a free-tier route is exhausted,
- research needs expand.

## 10. User decision

Statuses:

```text
PROPOSED
REVIEWING
ACCEPTED
REJECTED
DEFERRED
IMPLEMENTATION_REQUESTED
IMPLEMENTED
EXPIRED
```

Accepted does not mean automatically implemented.
