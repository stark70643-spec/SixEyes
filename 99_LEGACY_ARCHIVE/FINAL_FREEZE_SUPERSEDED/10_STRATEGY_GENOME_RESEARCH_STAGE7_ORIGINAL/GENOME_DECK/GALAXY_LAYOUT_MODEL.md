# Genome Deck Galaxy Layout Model

**Document ID:** `SIXEYES-GENOME-DECK-LAYOUT-001-LEGACY-E8FC3949`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Layout modes

```text
FAMILY_GALAXY
MARKET_GALAXY
REGIME_GALAXY
CAMPAIGN_ORBITS
GENERATION_ORBITS
VAULT_LIFECYCLE
HEALTH_FIELD
EDGE_DECAY_FIELD
PERFORMANCE_RISK
CORRELATION_MAP
```

## Node record

```text
node_id
strategy_id
strategy_version
genome_id
campaign_id
generation_id
instrument_scope
strategy_family
lifecycle_status
vault_status
health_state
survivability_state
edge_decay_state
confidence
fitness_score
net_return
max_drawdown
correlation_cluster
x
y
z
radius
cluster_id
orbit_id
labels
warnings
updated_at
```

## Cluster record

```text
cluster_id
mode
name
description
centroid
member_count
aggregate_metrics
health_summary
warning_count
```

## Positioning

Layout calculation may use:

- deterministic radial grouping,
- force-directed layout,
- UMAP,
- t-SNE for research only,
- PCA,
- correlation distance,
- MarketDNA/strategy phenotype distance.

Any learned or stochastic layout stores:

- algorithm,
- version,
- parameters,
- seed,
- input feature version.

## Stability

Live updates should minimize unnecessary node movement.

A stable layout preserves the user's mental map.

## Level of detail

At distant zoom:

- clusters,
- aggregate health,
- member count.

At medium zoom:

- bubbles,
- short labels,
- status indicators.

At close zoom:

- full identity,
- metrics,
- warnings,
- lineage links.

## Accessibility

- keyboard navigation,
- screen-reader summary list,
- reduced-motion mode,
- text status labels,
- high-contrast mode,
- focus outline,
- no color-only meaning.
