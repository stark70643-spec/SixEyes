# Conflict Detection and Arbitration

**Document ID:** `SIXEYES-GOD-CONFLICT-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Conflict families

```text
DATA_VALUE
TIMESTAMP
IDENTITY
METHODOLOGY
DIRECTIONAL
REGIME
NEWS_FACT
OPTIONS_POSITIONING
ACCOUNT_RULE
RISK
PROVIDER_HEALTH
MODEL_OUTPUT
POLICY_VERSION
```

## 2. Severity

```text
INFO
LOW
MODERATE
HIGH
CRITICAL
```

## 3. Conflict states

```text
DETECTED
ASSESSING
RESOLVED
RESOLVED_WITH_CAUTION
UNRESOLVED
REVIEW_REQUIRED
REJECTED_EVIDENCE
ARCHIVED
```

## 4. Resolution hierarchy

Candidate hierarchy:

```text
Security and legal authority
→ verified Account and Risk policy
→ primary official source
→ verified raw primary data
→ certified deterministic derivation
→ independent high-authority confirmation
→ provider-derived analytic with disclosed methodology
→ model output
→ heuristic
```

The hierarchy is conflict-type-specific and versioned.

## 5. Permitted automatic resolution

Automatic resolution may occur only when policy defines a clear winner, for example:

- actual contract identity from verified Registry beats continuous-symbol inference,
- current verified Rule Profile beats an older superseded profile,
- official correction beats the original official release after correction time,
- verified raw data beats stale provider-derived analytics.

## 6. Prohibited automatic resolution

Require block or review when:

- Account rules conflict critically,
- deterministic Risk results conflict,
- two high-authority sources disagree materially,
- methodology cannot be reconciled,
- source independence is unknown,
- evidence may be corrupted,
- policy versions conflict.

## 7. Conflict result

```text
conflict_id
conflict_type
severity
claim_records
evidence_ids
resolution_policy_id
state
winning_claim_id
rejected_claim_ids
resolution_reason
confidence
production_impact
created_at
resolved_at
expires_at
```

## 8. No silent suppression

All material conflicts remain in the decision trace, including resolved conflicts.

## 9. Negative evidence

Opposing evidence is not necessarily a conflict.

A bullish structure signal and bearish flow signal may coexist as negative evidence.

Conflict means claims cannot simultaneously be true under the declared semantics.

## 10. AI role

AI may summarize claims and suggest classification.

Deterministic policy or human review decides production impact.
