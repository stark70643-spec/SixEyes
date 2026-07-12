# Canonical Document Construction — Stage 12 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE12-001`  
**Status:** `FROZEN — RC1`
## Authority

- [ ] God Engine is not a single AI model.
- [ ] God Score is not probability of profit.
- [ ] God Engine cannot override Security, Licensing, Account, Risk, hard News, or failed Signal QA.
- [ ] God Engine cannot create or modify a Trade.
- [ ] Open Trades are never auto-closed by Runtime Control.
- [ ] Research recommendation cannot change production directly.

## Evidence trust

- [ ] Required and critical evidence are explicit.
- [ ] Trust uses provenance, freshness, integrity, methodology, reproducibility, licensing, and security.
- [ ] Missing required evidence does not become neutral.
- [ ] Strong optional evidence cannot compensate for failed critical evidence.
- [ ] Model confidence remains separate from evidence trust.
- [ ] Trust expires with dependencies.

## Conflict arbitration

- [ ] Conflicts and negative evidence remain distinct.
- [ ] Resolution hierarchy is versioned by conflict type.
- [ ] Critical Account/Risk conflicts cannot auto-resolve permissively.
- [ ] Material conflicts remain visible after resolution.
- [ ] No-policy clear winner produces review or block.
- [ ] AI cannot silently choose the production truth.

## Engine health

- [ ] Capability health is evaluated independently.
- [ ] Security and licensing constrain health.
- [ ] Stale health cannot authorize production.
- [ ] Recovery uses hysteresis.
- [ ] Health does not independently approve a Signal.
- [ ] Degraded mode is explicit and policy-backed.

## God activation

- [ ] Hard blocks are checked before score.
- [ ] Hard block always prevents approval.
- [ ] Score cannot exceed confidence ceiling.
- [ ] Required unhealthy engine prevents approval.
- [ ] Critical unresolved conflict prevents approval.
- [ ] Decision expires at earliest dependency expiry.
- [ ] Signal lifecycle mutation remains in Stage 9 activation transaction.

## Governance

- [ ] Active policies are immutable and versioned.
- [ ] Ambiguous policy resolution fails closed.
- [ ] High-impact changes require approvals and rollback plan.
- [ ] Silence never equals approval.
- [ ] Human exception is scoped and time-bounded.
- [ ] Human override cannot bypass prohibited hard boundaries.

## Runtime control

- [ ] Most restrictive applicable state wins.
- [ ] Kill switches are scoped and auditable.
- [ ] Release requires recovery checks and approvals.
- [ ] Unknown state follows fail-closed policy.
- [ ] Rollback preserves historical data.
- [ ] Failed recovery leaves scope restricted.

## Drift and evolution

- [ ] Drift baselines are versioned.
- [ ] Drift can reduce health or activate controls.
- [ ] Production models are never silently retrained.
- [ ] Material failures enter Failure Memory.
- [ ] Evolution recommendation routes through Campaign and validation.
- [ ] Recommendation UI has no direct production apply action.

## Explainability and audit

- [ ] Decision shows strongest support and opposition.
- [ ] Missing evidence and health degradation are visible.
- [ ] Deterministic reason codes exist without AI.
- [ ] AI explanation is labeled and cannot add facts.
- [ ] Every directive, approval, rollback, and decision is auditable.
