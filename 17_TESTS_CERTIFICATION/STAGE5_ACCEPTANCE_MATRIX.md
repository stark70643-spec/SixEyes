# Canonical Document Construction — Stage 5 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE5-001`  
**Status:** `FROZEN — RC1`
## MIP authority

- [ ] MIP cannot create or modify a Trade.
- [ ] MIP cannot override Account, Risk, News, Security, or Licensing blocks.
- [ ] Market truth remains separate from Account actionability.
- [ ] Legacy visual theme is not restored.

## Evidence propagation

- [ ] Critical quality failure rejects certification.
- [ ] Stale required evidence produces STALE state.
- [ ] Failed required provider capability prevents full certification.
- [ ] Output confidence does not exceed the conservative input ceiling.
- [ ] Warnings propagate.
- [ ] Negative evidence propagates.
- [ ] Unresolved critical conflict blocks certification.
- [ ] Missing options remain missing rather than zero.

## Market State

- [ ] State is contract-specific and time-specific.
- [ ] Account state is excluded.
- [ ] Data trust is included.
- [ ] Session/calendar unknown blocks session-dependent certification.
- [ ] State transitions are versioned.
- [ ] Certified State has supporting evidence.

## Market Context

- [ ] Context references State.
- [ ] Timeframe, session, structure, options, news, and historical context are explicit.
- [ ] Certified Context includes opposing evidence.
- [ ] Stale Context cannot support tradable Signal activation.
- [ ] Account rules remain downstream.

## Market Memory

- [ ] Memory references immutable datasets.
- [ ] Signal and Trade outcome memory remain separate.
- [ ] Embedding model versions are stored.
- [ ] Retrieval returns quality, similarity method, and sample size.
- [ ] Rare critical failures are retained.

## Failure Memory

- [ ] Failure records preserve knowledge available at the time.
- [ ] Signal failure and Trade-management failure remain distinct.
- [ ] Existing negative evidence and missed warnings are stored.
- [ ] Critical failure matches can reduce or block certification.

## MarketDNA

- [ ] MarketDNA and StrategyGenome DNA are separate.
- [ ] Distance metrics are versioned.
- [ ] Missing dimensions remain missing.
- [ ] Cluster output is labeled model-derived.
- [ ] Similarity returns dimension coverage and quality adjustment.

## Knowledge Graph

- [ ] Facts and inferences are distinct.
- [ ] Every edge has evidence and time validity.
- [ ] Entity resolution is deterministic or unresolved.
- [ ] Graph technology is replaceable.
- [ ] Historical belief state can be reconstructed.

## Institutional Intelligence

- [ ] Directional bias is evidence, not permission.
- [ ] Certified output contains supporting and opposing evidence.
- [ ] Unresolved critical conflicts block certification.
- [ ] Missing capabilities and warnings remain visible.
- [ ] God Engine remains the later activation authority.
