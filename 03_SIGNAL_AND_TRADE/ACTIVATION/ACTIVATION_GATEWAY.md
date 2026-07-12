# Signal Activation Gateway

**Document ID:** `SIXEYES-SIGNAL-ACTIVATION-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Combine all required production gates into one deterministic activation decision.

## 2. Required gate order

```text
Candidate eligibility
→ Signal QA
→ Instrument and contract gate
→ Data-quality and freshness gate
→ News Risk gate
→ Account Rule gate
→ Deterministic Risk and Position Proposal gate
→ Strategy degraded-mode gate
→ God Engine gate
→ lifecycle activation transaction
```

## 3. Gate states

```text
PASS
PASS_WITH_CAUTION
REVIEW_REQUIRED
BLOCK
STALE
UNAVAILABLE
```

## 4. Hard versus advisory gates

### Hard

- candidate eligibility,
- Signal QA,
- Instrument Registry,
- required data quality,
- News hard block,
- Account Rule block,
- Risk block,
- licensing/security block,
- God hard rejection.

### Advisory

- optional options degradation,
- noncritical conflict,
- soft confidence reduction,
- cautionary News state,
- provider warning where required data remains valid.

Advisory gates may lead to `PASS_WITH_CAUTION`, not silent PASS.

## 5. God Engine boundary

God Engine may:

- synthesize certified evidence,
- resolve approved noncritical conflicts,
- score trust,
- approve or reject activation.

God Engine may not override:

- Security,
- Licensing,
- Account,
- deterministic Risk,
- hard News block,
- failed Signal QA,
- expired evidence.

## 6. Activation decision

```text
activation_decision_id
signal_candidate_id
signal_qa_result_id
news_risk_id
account_rule_decision_id
position_proposal_id
risk_decision_id
god_decision_id
gate_results
final_decision
reason_codes
warnings
created_at
expires_at
```

Final decision:

```text
ACTIVATE
ACTIVATE_WITH_CAUTION
BLOCK
RESEARCH_ONLY
REVIEW_REQUIRED
```

## 7. Activation transaction

When final decision permits activation, one transaction must:

1. create or finalize Signal identity,
2. set lifecycle `ACTIVE`,
3. set tradability `TRADABLE`,
4. set user action `NONE`,
5. store activation and expiry times,
6. store gate references,
7. create fired-Signal payload,
8. write domain event,
9. write audit event,
10. commit.

No partial fired state is allowed.

## 8. Pre-commit revalidation

Immediately before commit:

- candidate not stale,
- Signal not duplicated,
- Account decision still valid,
- Position Proposal still valid,
- News Risk still valid,
- God decision still valid,
- expiry time remains in future.

## 9. Failure

If any transactional step fails, the Signal remains non-active and non-tradable.
