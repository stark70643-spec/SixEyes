# Canonical Document Construction — Stage 4 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE4-001`  
**Status:** `FROZEN — RC1`
## Instrument Registry

- [ ] NQ and GC are the only active market roots.
- [ ] Tick value equals tick size × point value.
- [ ] Risk, target, and PnL calculations use Registry values.
- [ ] Outdated/conflicted contract economics block dependent Signal activation.
- [ ] Continuous contracts never replace actual Trade contract identity.
- [ ] Official exchange verification references and dates are stored.

## Data Engine

- [ ] Provider objects do not escape adapters.
- [ ] Contract resolution is exact, not fuzzy.
- [ ] Unknown mappings are quarantined.
- [ ] Original timestamps are preserved.
- [ ] Invalid events are not published as trusted market truth.
- [ ] Sequence gaps create quality records.
- [ ] Raw capture continues when session classification is unknown.

## Normalization

- [ ] Price conversion is provider-unit aware.
- [ ] Price aligns to exchange tick.
- [ ] Quantity unit is explicit.
- [ ] Duplicate detection is deterministic.
- [ ] Inferred aggressor side is labeled.
- [ ] Warnings propagate downstream.

## Session Calendar

- [ ] Exchange calendar is versioned and dynamically sourced.
- [ ] Trading date is distinct from UTC date.
- [ ] Holidays, early closes, and maintenance windows are supported.
- [ ] Unknown calendar blocks session-dependent Signal activation.
- [ ] Replay uses the historical calendar version.

## Feature Registry and formulas

- [ ] Every production feature references a formula ID/version.
- [ ] Feature type distinguishes measured, derived, heuristic, model, provider-derived, and composite.
- [ ] Missing and stale data policies are explicit.
- [ ] Formula equations, units, lookbacks, precision, and tests are defined.
- [ ] Empty or zero-denominator behavior is explicit.
- [ ] Formula changes create new versions.

## Live/replay equivalence

- [ ] Live and replay use the same normalizer, calendar, Registry, and formulas.
- [ ] Domain logic uses an injected Clock.
- [ ] Future leakage is prohibited.
- [ ] Deterministic output differences fail certification.
- [ ] External AI is recorded, fixture-based, substituted, or disabled.
