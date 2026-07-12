# Final Signal Activation Governance

**Document ID:** `SIXEYES-GOD-ACTIVATION-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Preconditions

Before the God Engine evaluates activation:

- Signal Candidate is production eligible,
- Signal QA did not fail,
- Security and licensing permit evaluation,
- Instrument Registry is valid,
- Account Rule Decision exists,
- deterministic Risk Decision exists,
- News Risk exists,
- runtime scope is not blocked,
- required evidence is current.

## 2. Hard-block boundary

Any active hard block produces:

```text
God decision = REJECT
```

or, for broad operational danger:

```text
God decision = HALT_SCOPE
```

The God Score is still recorded for diagnosis but cannot change the result.

## 3. Required evidence

Every policy identifies:

- required evidence types,
- critical evidence types,
- minimum trust,
- required health,
- tolerated degraded states,
- maximum conflict severity,
- minimum God Score,
- caution band.

## 4. Candidate score composition

Example components:

```text
evidence_trust_score
engine_health_score
cross-engine_agreement
freshness_score
reproducibility_score
negative_evidence_penalty
failure_memory_penalty
noncritical_conflict_penalty
```

Weights and ceilings are versioned.

## 5. Decision policy

Candidate logic after hard gates pass:

```text
score ≥ approval_threshold
and no caution condition
→ APPROVE

score ≥ caution_threshold
or permitted degraded condition
→ APPROVE_WITH_CAUTION

insufficient noncritical evidence
or policy ambiguity
→ REVIEW_REQUIRED

production dependencies incomplete
→ RESEARCH_ONLY

score below minimum
or required trust failure
→ REJECT
```

## 6. Decision contract

```text
god_decision_id
signal_candidate_id
policy_id
policy_version
evidence_trust_assessment_ids
conflict_ids
health_snapshot_ids
runtime_directive_ids
hard_block_records
god_score
score_components
confidence_ceiling
decision
reason_codes
warnings
strongest_support
strongest_opposition
unavailable_required_evidence
created_at
expires_at
decision_trace_id
```

## 7. Signal activation

The God decision is an input to the Stage 9 activation transaction.

The God Engine itself does not mutate Signal lifecycle.

## 8. Expiry

A God decision expires at the earliest dependency expiry.

An expired God decision cannot activate a Signal.

## 9. Review

`REVIEW_REQUIRED` is not an approval.

A reviewer may:

- reject,
- request new evidence,
- approve a policy-authorized noncritical exception.

A reviewer cannot bypass a hard block.
