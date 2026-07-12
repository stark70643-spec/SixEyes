# Failure Memory Architecture

**Document ID:** `SIXEYES-MIP-FAILURE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Failure Memory preserves conditions where Signals, strategies, models, providers, data pipelines, or decisions failed.

Failure Memory prevents the system from learning only from winners.

---

## 2. Failure families

```text
SIGNAL_FALSE_POSITIVE
SIGNAL_EXPIRED_BEFORE_ENTRY
SIGNAL_INVALIDATED
TRADE_LOSS
TRADE_MANAGEMENT_ERROR
ACCOUNT_RULE_BLOCK
NEWS_RISK_MISS
OPTIONS_MISREAD
REGIME_MISCLASSIFICATION
DATA_QUALITY_FAILURE
PROVIDER_FAILURE
MODEL_OUTPUT_FAILURE
STRATEGY_DECAY
GENOME_OVERFIT
GOVERNANCE_FAILURE
RUNTIME_RECOVERY_FAILURE
```

---

## 3. Failure record

```text
failure_id
failure_type
instrument
contract_id
source_signal_id
source_trade_id
source_strategy_id
source_genome_id
source_provider_id
source_model_id
event_time
detected_at
conditions
expected_outcome
actual_outcome
root_cause
contributing_factors
negative_evidence_that_existed
missed_warning
severity
confidence
quality_state
remediation
retest_required
source_artifact_ids
created_at
```

---

## 4. No blame rewriting

A failure record preserves what the system knew at the time.

Later knowledge may be attached as retrospective analysis but cannot rewrite the original decision context.

---

## 5. Trade versus Signal failure

A valid Signal may have a poor actual Trade outcome because of:

- late entry,
- different stop,
- over-sizing,
- partial exit choice,
- slippage,
- user modification.

These must not be merged into one failure class.

---

## 6. Failure retrieval

Failure Memory is queried during:

- Market Context,
- Signal QA,
- Strategy validation,
- Genome evolution,
- God Engine review,
- provider comparison,
- model routing.

Critical matching failures may reduce confidence or block certification according to versioned policy.

---

## 7. Retention

Rare critical failures receive protected retention.

Compression policies cannot remove them solely because sample frequency is low.
