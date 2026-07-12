# Historical Data Management Frontend

**Document ID:** `SIXEYES-UI-HISTORICAL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Theme

- dark-purple foundation,
- lime-green primary highlights,
- large bold typography,
- high contrast,
- original SixEyes identity.

## Main sections

```text
Historical Data Manager
Historical Data Creator
Dataset Catalog
Coverage
Quality and Gaps
Imports
Compilers
Replay Bundles
Backtest Datasets
Storage
Retention
Rights
Audit
```

## Manager view

Show:

- datasets,
- layers,
- source class,
- NQ/GC and contracts,
- coverage,
- partitions,
- quality,
- gaps,
- readiness,
- rights,
- storage,
- lineage,
- latest compiler version.

## Creator view

Show:

- capture mode,
- active sources,
- event throughput,
- queue depth,
- open partitions,
- checkpoints,
- data-loss risk,
- last sealed partition,
- storage usage,
- capture health.

## Dataset detail

Show:

- manifest,
- checksum,
- partitions,
- quality report,
- lineage graph,
- rights,
- retention,
- replay eligibility,
- warnings.

## Replay creation

Require:

- instrument,
- contracts,
- time range,
- datasets,
- ordering policy,
- policy/model fixtures,
- quality acceptance,
- rights verification.

## Safety

Destructive retention actions require impact preview, typed confirmation, approval where required, and audit.

## Accessibility

- keyboard navigation,
- no color-only quality meaning,
- text state labels,
- large controls,
- screen-reader summaries,
- reduced motion.
