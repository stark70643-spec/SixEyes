# Historical Data Layer Model

**Document ID:** `SIXEYES-HIST-LAYERS-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Layer rules

### RAW

Allowed transformations:

- envelope creation,
- encryption,
- compression,
- partitioning,
- checksum generation.

Not allowed:

- field correction,
- inferred values,
- timezone replacement,
- deduplication that deletes evidence.

### NORMALIZED

Allowed:

- canonical field mapping,
- unit normalization,
- timezone normalization,
- symbol mapping,
- explicit nulls,
- source-specific metadata preservation.

### VALIDATED

Adds:

- quality state,
- gap records,
- duplicate records,
- anomaly records,
- sequence continuity,
- session/calendar validation.

### DERIVED

Includes:

- bars,
- sessions,
- indicators,
- Market State,
- options analytics,
- News Risk,
- theoretical Signal outcome,
- PnL snapshots.

Every derived record references exact source datasets and methodology.

### COMPILED

A compilation specification defines:

- input datasets,
- filters,
- contract policy,
- time range,
- schema,
- feature set,
- quality thresholds,
- rights,
- output partitions.

### REPLAY

A replay bundle seals the historically available evidence and policy/model versions.

## No in-place promotion

A RAW partition never becomes NORMALIZED in place.

Each layer receives a new identity and lineage edge.

## Correction model

```text
original artifact
→ correction or superseding artifact
→ updated manifest
→ new checksum
```

The original remains discoverable unless deletion is legally required.
