# Data Routing and Fallback

**Document ID:** `SIXEYES-ROUTER-DATA-001-LEGACY-7A6FCE1E`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Purpose

Route canonical capability requests to verified providers.

## Routing request

```text
capability
market
instrument
data_type
freshness_requirement
latency_requirement
historical_range
license_requirement
storage_requirement
preferred_provider
fallback_allowed
```

## Routing result

```text
selected_provider
selected_adapter
selected_capability
routing_policy_version
fallback_chain
decision_reason
health_snapshot_reference
license_decision_reference
credential_reference
expires_at
```

The credential reference is internal and never returned to the frontend.

## Routing priority

1. capability available,
2. entitlement valid,
3. license permits intended use,
4. credential valid,
5. health acceptable,
6. freshness acceptable,
7. latency class acceptable,
8. cost policy acceptable,
9. primary/fallback preference.

## Fallback

Fallback may occur automatically only when:

- the routing policy explicitly allows it,
- capability equivalence is verified,
- license rights are compatible,
- data semantics are normalized,
- the change is audited,
- safety-sensitive consumers are notified.

Provider switching that changes methodology or data meaning requires review.

## Signal effect

If required live data becomes unavailable:

```text
ACTIVE + TRADABLE
→ ACTIVE + NOT_TRADABLE
```

or:

```text
→ BLOCKED
```

depending on policy.

If the Signal's time, price, session, or news window also expires, it transitions to `EXPIRED`.
