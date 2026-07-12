# Canonical Document Construction — Stage 7 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE7-001`  
**Status:** `FROZEN — RC1`
## Authority

- [ ] Strategy research cannot create or modify a Trade.
- [ ] Campaign winners cannot self-promote.
- [ ] Vaulted does not mean active.
- [ ] Active strategy does not mean fired Signal.
- [ ] AI cannot promote or silently mutate production.

## IDs and lineage

- [ ] Campaign IDs use `#CAMP-01` format.
- [ ] Genome IDs begin with `#` and contain at least 3 uppercase alphanumeric characters.
- [ ] Generation IDs use `GEN-01` format.
- [ ] IDs are immutable and never reused.
- [ ] Founders have no parents.
- [ ] Mutation has exactly one parent.
- [ ] Crossover has at least two parents.
- [ ] Genotype changes create new Genome IDs.

## Strategy Specification

- [ ] Required capabilities and features are explicit.
- [ ] Entry, stop, target, expiry, and invalidation are explicit.
- [ ] Known failure modes are mandatory.
- [ ] Degraded-mode policy is explicit.
- [ ] Strategies use TP1 1:1 and TP2 1:2 structures.
- [ ] Signal candidate remains separate from active Signal.

## Campaigns

- [ ] Datasets and checksums are frozen.
- [ ] Random seed and environment are recorded.
- [ ] Campaigns are isolated from production.
- [ ] Stop conditions are explicit.
- [ ] Completion produces survivor, rejected, and failure sets.

## Evolution

- [ ] Mutation and crossover are deterministic by seed.
- [ ] Offspring pass schema and semantic validation.
- [ ] Invalid offspring are recorded.
- [ ] Crossover requires compatible schemas.
- [ ] Diversity is not parameter-only.
- [ ] Elite share is bounded.

## Fitness and survivability

- [ ] Return is not the only fitness metric.
- [ ] Hard gates run before composite score.
- [ ] Missing metrics do not become favorable.
- [ ] Out-of-sample, walk-forward, cost, regime, parameter, and Monte Carlo tests exist.
- [ ] Future leakage is prohibited.
- [ ] Failure Memory is queried.
- [ ] Validation evidence can expire.

## Strategy Vault

- [ ] Vaulted versions are immutable.
- [ ] Activation requires approval and rollback.
- [ ] Monitoring covers drift and edge decay.
- [ ] Retirement preserves history.
- [ ] Resurrection requires a new Campaign and revalidation.

## Genome Deck

- [ ] Supports 1,000+ nodes.
- [ ] Uses canvas/WebGL or equivalent scalable rendering.
- [ ] Data layout is computed outside the browser.
- [ ] Color is not the only status signal.
- [ ] Keyboard and screen-reader alternatives exist.
- [ ] Live updates preserve layout stability.
- [ ] No execution controls exist.
