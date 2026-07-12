# Governance Change Control

**Document ID:** `SIXEYES-GOV-CHANGE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Change classes

```text
STANDARD
NORMAL
EMERGENCY
SECURITY
DATA_CORRECTION
ROLLBACK
POLICY_FREEZE
```

## Required change package

- change request,
- affected scope,
- current and target versions,
- reason,
- dependency analysis,
- test evidence,
- replay evidence where applicable,
- security and licensing review,
- migration plan,
- rollback plan,
- monitoring plan,
- approvals.

## Emergency change

An emergency may:

- activate a kill switch,
- pause or halt a scope,
- rollback to an approved safe version.

Emergency change cannot:

- delete audit history,
- increase Account risk,
- bypass Security or Licensing,
- auto-close Trades.

## Post-change review

Every emergency change receives a retrospective review and permanent resolution plan.

## Architecture freeze

A frozen architecture item requires a new approved version to change.

The freeze record remains historical.
