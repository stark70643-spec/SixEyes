# Canonical Document Construction — Stage 15 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE15-001`  
**Status:** `FROZEN — RC1`
## Identity and lifecycle

- [ ] Strategy, Genome, Campaign, Generation, and Run remain distinct.
- [ ] Genome IDs match `#` plus at least three alphanumeric characters.
- [ ] Campaign IDs are sequential `#CAMP-01` onward.
- [ ] Generation IDs are sequential `GEN-01` onward.
- [ ] Genome parameters are immutable.
- [ ] Mutation creates new Genome ID.
- [ ] Retired does not mean deleted.

## Strategy Specification

- [ ] Thesis, expected edge, dependencies, and failure modes are explicit.
- [ ] Entry/stop/target/expiry/invalidation are testable.
- [ ] News, options, Account, and Risk interfaces are declared.
- [ ] Approved Strategy version is immutable.
- [ ] Missing required capability prevents Campaign readiness.

## Campaign and Generation

- [ ] Campaign has bounded hypothesis, datasets, search space, budget, and stop conditions.
- [ ] Invalid Genomes remain recorded.
- [ ] Generation ranking includes diversity controls.
- [ ] High score cannot eliminate all diversity.
- [ ] AI-assisted search remains schema constrained.
- [ ] Campaign stop reasons are explicit.

## Backtest and validation

- [ ] Exact historical manifests and actual contracts are referenced.
- [ ] Future leakage is prohibited.
- [ ] Train/validation/test separation is explicit.
- [ ] Walk-forward and regime validation are supported.
- [ ] Cost, slippage, fill, latency, News, and options assumptions are versioned.
- [ ] Hard failure blocks promotion regardless of score.
- [ ] Aggregate score cannot exceed confidence ceiling.
- [ ] No single metric can authorize promotion.

## Promotion

- [ ] Research, Shadow, Limited, and Active remain separate.
- [ ] Promotion requires Governance approval.
- [ ] Shadow Signals are not tradable.
- [ ] Limited production restrictions are explicit.
- [ ] Promotion cannot bypass Risk, News, God, or runtime controls.
- [ ] Rollback and monitoring plan are required.

## Decay and survivability

- [ ] Temporary drawdown is not automatically alpha decay.
- [ ] Decay uses baseline and observation windows.
- [ ] Critical deterioration can quarantine.
- [ ] Decay never closes an open Trade.
- [ ] Revalidation is required before reinstatement.
- [ ] Survivability covers regime, cost, provider, News, Account, and correlation risk.

## Failure Memory

- [ ] Failed Genomes and Campaigns remain visible.
- [ ] Failure Memory can penalize or block similar research.
- [ ] Failure Memory is not a permanent blacklist.
- [ ] Similarity and mitigation are explicit.
- [ ] Later root-cause updates do not rewrite original knowledge state.

## Genome Deck

- [ ] Supports up to 1,000 active nodes.
- [ ] One node references one Strategy-Genome production identity.
- [ ] Node size and color meanings are visible.
- [ ] Layout is derived and non-authoritative.
- [ ] Categories include instrument, family, status, Campaign, Generation, survivability, and decay.
- [ ] Search, filters, compare, and accessible list view exist.
- [ ] Galaxy cannot edit parameters, promote, retire, activate Signals, or create Trades.

## Reproducibility

- [ ] Exact code, environment, seed, datasets, formulas, features, and outputs are sealed.
- [ ] Model-assisted research stores model route and fixtures.
- [ ] Non-reproducible result cannot receive normal promotion.
- [ ] Failed runs remain in the audit trail.
