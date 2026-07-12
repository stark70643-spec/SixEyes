# Historical Storage and Partitioning

**Document ID:** `SIXEYES-HIST-STORAGE-001`  
**Version:** `2.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Logical partition keys

Candidate hierarchy:

```text
dataset_family
layer
source/provider
instrument
actual contract
data_type
trading_date
hour or shard when necessary
```

## Partition objectives

- bounded file size,
- efficient date/contract filtering,
- append safety,
- compaction efficiency,
- deterministic replay order,
- rights and retention isolation,
- manageable repair scope.

## Open partition lifecycle

```text
OPEN
CHECKPOINTED
CLOSING
SEALED
QUARANTINED
SUPERSEDED
ARCHIVED
DELETION_REQUIRED
```

Only SEALED partitions may enter READY datasets.

## File format

Format is implementation-specific but must support:

- fixed schema,
- typed decimals,
- timestamp precision,
- null preservation,
- compression,
- column pruning where appropriate,
- stable checksums.

## Object naming

Object paths are locators, not identities.

Partition identity comes from the manifest.

## Atomic sealing

1. finish write,
2. flush,
3. calculate checksum,
4. persist partition manifest,
5. mark SEALED,
6. publish catalog event.

## Partial files

Incomplete files are quarantined.

They are never silently treated as complete coverage.
