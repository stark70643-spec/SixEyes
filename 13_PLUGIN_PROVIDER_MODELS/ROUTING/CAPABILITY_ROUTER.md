# Capability-Based Provider Router

**Document ID:** `SIXEYES-CAPABILITY-ROUTER-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Inputs

```text
capability_id
market
instrument
contract
environment
freshness requirement
latency requirement
quality requirement
storage requirement
license requirement
cost policy
privacy policy
runtime state
provider health
entitlement state
credential state
route policy
```

## 2. Candidate eligibility

A route is eligible only when:

- capability confirmed,
- plugin instance ACTIVE,
- credentials valid if required,
- entitlement valid,
- licensing valid,
- security review passed,
- health acceptable,
- schema compatible,
- market coverage confirmed,
- runtime scope permits use.

## 3. Ranking

Candidate factors:

- reliability,
- freshness,
- latency,
- data quality,
- historical completeness,
- methodology transparency,
- cost,
- license suitability,
- replay suitability,
- operational complexity.

Hard requirements are filters, not weights.

## 4. Route types

```text
PRIMARY
SECONDARY
FALLBACK
SHADOW
RESEARCH_ONLY
DISABLED
```

## 5. No silent switch

A production route switch records:

- prior route,
- new route,
- reason,
- state,
- policy,
- time,
- downstream impact,
- audit reference.

## 6. Shadow route

A shadow route may compare providers without affecting production decisions.

## 7. Fallback

Fallback is allowed only when:

- capability policy permits,
- quality and rights remain sufficient,
- degraded mode is declared,
- warnings are shown,
- confidence ceiling is applied.

## 8. Failure

No eligible route:

```text
capability_state = UNAVAILABLE
production impact = policy-defined block/degrade/review
```
