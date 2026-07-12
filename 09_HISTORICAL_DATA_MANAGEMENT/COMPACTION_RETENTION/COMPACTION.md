# Historical Data Compaction

**Document ID:** `SIXEYES-HIST-COMPACTION-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

Combine many small sealed partitions into fewer efficient partitions without changing canonical records.

## Preconditions

- all inputs SEALED,
- checksums valid,
- schemas compatible,
- rights compatible,
- retention policies compatible,
- no unresolved correction,
- deterministic record ordering defined.

## Compaction workflow

```text
select inputs
→ lock compaction set
→ read and verify
→ deterministic ordering
→ preserve all valid records
→ write compacted partition
→ checksum
→ verify record count and semantic checksum
→ create lineage
→ supersede inputs
→ update manifest
```

## Rules

- no record loss,
- no unapproved deduplication,
- no semantic field change,
- source partition IDs remain in lineage,
- original partitions remain until retention policy permits deletion,
- failed compaction leaves source partitions authoritative.

## Compaction job states

```text
PLANNED
RUNNING
VERIFYING
COMPLETED
FAILED
ROLLED_BACK
ARCHIVED
```
