# Historical Data Lineage

**Document ID:** `SIXEYES-HIST-LINEAGE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Lineage edge types

```text
CAPTURED_FROM
IMPORTED_FROM
NORMALIZED_FROM
VALIDATED_FROM
DERIVED_FROM
COMPILED_FROM
COMPACTED_FROM
REPAIRED_FROM
SUPERSEDES
CORRECTS
ROLLS_FROM
BUNDLED_IN
```

## Lineage edge

```text
lineage_edge_id
from_artifact_id
to_artifact_id
edge_type
methodology_id
methodology_version
created_at
reason
```

## Requirements

- no orphan compiled dataset,
- no derived dataset without inputs,
- repair references original and replacement,
- compaction references all source partitions,
- replay bundle references exact datasets,
- lineage traversal is cycle-safe,
- deleted-by-law artifacts preserve permitted tombstone metadata.

## Provenance query

The user can answer:

```text
Where did this value come from?
Which provider?
Which raw partition?
Which adapter?
Which compiler?
Which formula?
Which correction?
Which policy version?
```
