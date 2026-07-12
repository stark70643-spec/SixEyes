# Formula Governance

**Document ID:** `SIXEYES-FORMULA-GOV-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Required formula specification

Every formula must define:

- formula ID,
- name,
- purpose,
- exact equation,
- variable definitions,
- units,
- instrument scope,
- timeframe/session scope,
- lookback,
- warmup,
- initialization,
- missing-data behavior,
- stale-data behavior,
- precision and rounding,
- invalid-input behavior,
- expected range,
- calibration method,
- source references,
- formula version,
- deterministic test vectors,
- property-based tests,
- owner,
- status,
- deprecation/migration plan.

## Authority

A formula name without an equation is not implementation authority.

Production logic must reference a formula ID and version.

## Numeric rules

- Persist money as fixed decimal.
- Align prices to the Instrument Registry tick.
- Use explicit tolerances.
- Avoid division by zero.
- Define behavior for empty windows.
- Define population versus sample variance.
- Define annualization constants where used.
- Do not mix contract quantity with underlying units silently.

## Heuristic rules

A heuristic must disclose:

- threshold source,
- calibration dataset,
- false-positive/false-negative behavior,
- instrument differences,
- regime dependence.

## Changes

Changing a threshold, lookback, equation, or missing-data policy creates a new formula version.

Old results remain reproducible.
