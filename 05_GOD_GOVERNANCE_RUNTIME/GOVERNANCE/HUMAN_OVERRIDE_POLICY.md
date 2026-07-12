# Human Override and Exception Policy

**Document ID:** `SIXEYES-GOV-OVERRIDE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Permitted human action

A human may:

- impose a stricter state,
- reject a Signal,
- require review,
- accept a permitted caution,
- approve a noncritical policy exception,
- initiate rollback,
- release a control after recovery checks.

## Prohibited override

A human cannot use an override to:

- bypass Security,
- bypass Licensing,
- bypass verified Account rules,
- bypass deterministic Risk,
- revive an expired or invalidated Signal,
- create an unconfirmed Trade,
- expose credentials,
- erase audit history.

## Exception record

```text
exception_id
policy_id
scope
condition
permitted_action
prohibited_actions
reason
reviewer
created_at
expires_at
audit_reference
```

## Expiry

Exceptions are time-bounded and scope-bounded.

Permanent exceptions require a normal policy change.
