# Gap and Repair Policy

## Gap types

```text
EXPECTED_CLOSED
PROVIDER_UNAVAILABLE
CAPTURE_LOSS
SEQUENCE_GAP
PARTIAL_SESSION
MISSING_CONTRACT
OPTIONS_SNAPSHOT_GAP
NEWS_SOURCE_GAP
STATE_EVENT_GAP
UNKNOWN
```

## Permitted repairs

- remove exact duplicates from normalized/compiled layers,
- restore deterministic ordering,
- rebuild bars from trusted lower-level events,
- replace corrupt partition with verified source copy,
- merge independently verified overlapping partitions,
- correct metadata through superseding version,
- backfill from an approved source with explicit source class,
- mark unavailable intervals.

## Prohibited repairs

- fabricate missing ticks,
- fabricate DOM,
- infer an option trade as fact,
- invent News,
- create a Signal/Trade event that never occurred,
- erase a gap from quality reporting.

## Repair record

Every repair stores:

- source artifact,
- replacement artifact,
- repair method,
- reason,
- authority,
- quality before/after,
- source rights,
- created time,
- approval where required.
