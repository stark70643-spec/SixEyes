# Signal Candidate Pipeline

**Document ID:** `SIXEYES-SIGNAL-CANDIDATE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Candidate creation

A Strategy evaluation may create a Signal candidate only when:

- Strategy status permits production evaluation,
- Strategy version is current,
- Genome is eligible,
- instrument and actual contract are resolved,
- Market State and Context are certified,
- required capabilities are available,
- required inputs are fresh,
- entry, stop, targets, expiry, and invalidation are calculable.

## 2. Candidate fields

```text
signal_candidate_id
proposed_signal_id
strategy_evaluation_id
strategy_id
strategy_version
genome_id
campaign_id
generation_id
instrument
contract_id
direction
setup_type
tier_candidate
created_at
event_time
entry_zone
suggested_entry
current_price
maximum_chase_price
entry_window
stop_candidate
structural_invalidation
tp1_candidate
tp2_candidate
expiry_candidate
invalidation_conditions
account_requirements
news_requirements
options_requirements
supporting_evidence
negative_evidence
conflicts
missing_capabilities
quality_state
freshness_state
candidate_confidence
result
schema_version
```

## 3. Candidate identity

A candidate ID and final Signal ID are distinct.

A candidate may be rejected without consuming a public Signal ID, depending on configured identity policy.

Once a Signal ID is assigned, it is immutable.

## 4. Price structure

The candidate must define:

- entry-zone low and high,
- suggested entry,
- current price,
- maximum chase price,
- stop,
- structural invalidation,
- TP1,
- TP2,
- price-based expiry conditions.

Every price must align to the Instrument Registry tick.

## 5. Entry window

The entry window may include:

- start time,
- end time,
- permitted session,
- maximum delay,
- maximum chase,
- prerequisite confirmation,
- prohibited News window.

## 6. Candidate confidence

Candidate confidence is not activation authority.

It is bounded by:

- Strategy evaluation confidence,
- MIP confidence,
- options confidence where required,
- News source confidence,
- data quality,
- provider health,
- historical similarity quality,
- Failure Memory risk.

## 7. Candidate failure

A candidate becomes `BLOCKED_CANDIDATE` or `REJECTED_CANDIDATE` when:

- required evidence failed,
- price geometry is invalid,
- target reward-to-risk is invalid,
- contract identity is unresolved,
- critical conflict exists,
- required capability is missing,
- candidate is stale before activation,
- Strategy is no longer eligible.

## 8. Research candidates

A Research candidate may retain incomplete Account or production-gate information.

It cannot become fired or tradable.
