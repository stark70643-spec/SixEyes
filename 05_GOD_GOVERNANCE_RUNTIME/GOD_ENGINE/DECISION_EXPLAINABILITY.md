# God Decision Explainability and Trace

**Document ID:** `SIXEYES-GOD-EXPLAIN-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Required explanation sections

- final decision,
- applicable policy,
- hard blocks checked,
- evidence used,
- evidence rejected or unavailable,
- trust scores,
- resolved conflicts,
- unresolved conflicts,
- health state,
- score components,
- confidence ceiling,
- strongest support,
- strongest opposition,
- Failure Memory matches,
- warnings,
- expiry,
- next permitted actions.

## Explanation layers

```text
SUMMARY
OPERATOR
AUDIT
TECHNICAL
REPLAY
```

## Deterministic explanation

Core reason codes and numerical contributions are generated from the deterministic decision.

AI may create a natural-language summary but:

- it is labeled,
- it cites decision-trace fields,
- it cannot introduce new facts,
- it cannot alter the decision,
- it is not required for replay.

## No hidden override

If a reviewer approves a permitted exception, the trace shows:

- policy clause,
- reviewer,
- reason,
- affected noncritical condition,
- expiry,
- audit reference.

## UI

The user can inspect:

```text
Why approved?
Why caution?
Why rejected?
What changed?
What is missing?
Which engine is degraded?
Which rule is binding?
```
