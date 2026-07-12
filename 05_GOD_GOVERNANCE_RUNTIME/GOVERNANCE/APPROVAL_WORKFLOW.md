# Governance Approval Workflow

**Document ID:** `SIXEYES-GOV-APPROVAL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Workflow

```text
Change proposed
→ impact assessed
→ evidence attached
→ validation completed
→ approval requirements resolved
→ reviewers decide
→ effective version scheduled
→ deployment or activation
→ post-change monitoring
→ closure or rollback
```

## Approval states

```text
DRAFT
SUBMITTED
VALIDATING
AWAITING_APPROVAL
APPROVED
REJECTED
EXPIRED
WITHDRAWN
IMPLEMENTED
ROLLED_BACK
ARCHIVED
```

## Approval record

```text
approval_request_id
change_type
target_scope
target_version
current_version
reason
evidence_ids
validation_report_ids
risk_assessment
rollback_plan
required_roles
approvals
rejections
status
requested_by
requested_at
expires_at
implemented_at
```

## Separation of duties

High-impact changes may require different people or roles for:

- request,
- validation,
- approval,
- implementation.

Single-user deployments may use explicit self-approval but must still preserve each role action separately.

## Approval expiry

Approval expires if:

- target artifact changes,
- validation expires,
- environment changes materially,
- rollback target becomes invalid,
- approval window ends.

## No implicit approval

Silence or elapsed time never equals approval.
