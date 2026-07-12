# Strategy Engine Architecture

**Document ID:** `SIXEYES-STRATEGY-ENGINE-001-LEGACY-C717B6D8`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Purpose

The Strategy Engine evaluates versioned Strategy Specifications against certified MIP, options, news, session, and feature evidence.

It produces:

```text
NO_CANDIDATE
RESEARCH_CANDIDATE
SIGNAL_CANDIDATE
BLOCKED_CANDIDATE
```

It does not produce a Trade.

## Inputs

- Strategy Specification
- Genome parameters
- Market State
- Market Context
- Institutional Assessment
- options/dealer evidence
- News Risk
- session/calendar
- Feature values
- data quality and provider health
- Account compatibility metadata

## Evaluation sequence

```text
Eligibility check
→ Required capability check
→ Freshness check
→ Quality check
→ Session check
→ Regime check
→ Setup detection
→ Entry-zone calculation
→ Stop and target calculation
→ Expiry and invalidation calculation
→ Negative-evidence collection
→ Candidate confidence
→ Candidate result
```

## Strategy result

```text
strategy_evaluation_id
strategy_id
strategy_version
genome_id
campaign_id
generation_id
instrument
contract_id
event_time
result
setup_type
direction
entry_zone
stop_candidate
target_candidates
expiry_candidate
invalidation_candidate
confidence
supporting_evidence
negative_evidence
conflicts
quality_state
freshness_state
missing_capabilities
warnings
```

## Hard rules

- A strategy cannot evaluate with unverified instrument economics when risk-dependent output is required.
- Required options/news capabilities must be present.
- Stale Context blocks a production Signal candidate.
- Unknown session blocks session-dependent strategies.
- The Strategy Engine cannot use future data.
- The same strategy version must behave identically in live and replay for deterministic inputs.

## Candidate versus Signal

A `SIGNAL_CANDIDATE` is not `ACTIVE + TRADABLE`.

It must pass downstream Signal QA and governance.
