# God Engine Supervisory Meta-Controller

**Document ID:** `SIXEYES-GOD-ENGINE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Inputs

- Signal Candidate,
- Signal QA Result,
- Market State,
- Market Context,
- Institutional Assessment,
- options/dealer analytics,
- News Risk,
- Account Rule Decision,
- Position Proposal,
- deterministic Risk Decision,
- Strategy and Genome status,
- provider/plugin/model health,
- licensing and security state,
- Failure Memory,
- drift alerts,
- runtime directives,
- governance policies.

## 2. Processing chain

```text
Resolve policy
→ verify decision dependencies
→ assemble evidence
→ classify provenance
→ calculate evidence trust
→ identify negative evidence
→ detect conflicts
→ arbitrate permitted conflicts
→ assess engine/capability health
→ apply hard-block boundaries
→ calculate supervisory score
→ create decision
→ create explanation
→ expire decision at earliest dependency expiry
```

## 3. Decision states

```text
APPROVE
APPROVE_WITH_CAUTION
REJECT
REVIEW_REQUIRED
RESEARCH_ONLY
HALT_SCOPE
```

## 4. God Score

The God Score is a bounded supervisory confidence score from 0 to 100.

It may summarize:

- evidence trust,
- cross-engine agreement,
- health,
- freshness,
- data quality,
- reproducibility,
- historical failure risk,
- unresolved noncritical conflict.

It is not:

- probability of profit,
- expected return,
- position size,
- permission to bypass a hard rule.

## 5. Conservative ceiling

The final score cannot exceed critical evidence, health, freshness, and policy ceilings.

Strong optional evidence cannot compensate for missing required evidence.

## 6. Time bounding

God Decision expiry is the earliest applicable expiry among:

- Signal Candidate,
- Signal QA,
- News Risk,
- Account Rule Decision,
- Risk Decision,
- Market Context,
- required options evidence,
- provider-health snapshot,
- policy validity.

## 7. Determinism

Given identical:

- evidence,
- policies,
- scoring versions,
- runtime state,
- timestamps,

the production God decision must be identical.

AI-generated explanations do not alter the deterministic decision.

## 8. Negative evidence

The decision trace must show:

- strongest supporting evidence,
- strongest opposing evidence,
- unavailable required evidence,
- unresolved conflicts,
- health degradations,
- Failure Memory matches.

## 9. Research mode

Research evaluation may produce `RESEARCH_ONLY` with incomplete production dependencies.

Research output cannot activate a live Signal.
