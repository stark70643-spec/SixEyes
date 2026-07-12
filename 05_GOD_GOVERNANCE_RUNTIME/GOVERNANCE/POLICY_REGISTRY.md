# Governance Policy Registry

**Document ID:** `SIXEYES-GOV-POLICY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Policy families

```text
GOD_ACTIVATION
EVIDENCE_TRUST
CONFLICT_ARBITRATION
ENGINE_HEALTH
RUNTIME_CONTROL
KILL_SWITCH
ROLLBACK
RECOVERY
DRIFT
MODEL_PROVIDER_ROUTING
STRATEGY_PROMOTION
NEWS_RISK
ACCOUNT_RULE
DATA_RETENTION
AUDIT
EXCEPTION
```

## Policy record

```text
policy_id
policy_family
name
version
scope
status
precedence
rules
effective_from
effective_to
owner
required_approvals
supersedes_policy_id
compatibility_constraints
rollback_policy_id
created_at
approved_at
approved_by
```

## Status

```text
DRAFT
REVIEWING
APPROVED
ACTIVE
SUPERSEDED
REVOKED
ARCHIVED
```

## Precedence

More restrictive valid policy wins when policies overlap, unless an explicit higher-authority precedence rule applies.

## Immutability

An ACTIVE policy version is immutable.

Changes create a new version.

## Policy resolution

Every production decision stores the resolved policy IDs and versions.

Ambiguous resolution fails closed.
