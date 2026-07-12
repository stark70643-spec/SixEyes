# Historical Jobs and Compiler Architecture

**Document ID:** `SIXEYES-HIST-JOBS-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Job families

```text
IMPORT
CAPTURE
NORMALIZE
VALIDATE
QUALITY_SCORE
GAP_SCAN
REPAIR
COMPILE_BARS
COMPILE_SESSIONS
COMPILE_FEATURES
BUILD_REPLAY
BUILD_BACKTEST
ARCHIVE
DELETE_BY_POLICY
```

## Job states

```text
QUEUED
RUNNING
PAUSED
RETRYING
SUCCEEDED
SUCCEEDED_WITH_WARNINGS
FAILED
CANCELLED
QUARANTINED
```

## Job fields

```text
job_id
job_type
dataset_id
source_dataset_ids
requested_by
configuration_version
job_version
status
priority
created_at
started_at
completed_at
checkpoint
progress
retry_count
error_category
error_message
output_dataset_id
correlation_id
```

## Idempotency

Jobs use deterministic scope keys.

Examples:

```text
normalize:{raw_partition_id}:{normalizer_version}
quality:{dataset_id}:{quality_version}
compile_bars:{dataset_id}:{bar_spec}:{compiler_version}
build_replay:{dataset_ids}:{replay_version}
```

## Checkpoints

Long-running jobs persist checkpoints.

A resumed job must not duplicate output.

## Compiler authority

A compiler must declare:

- input schemas,
- output schema,
- compiler version,
- formula versions,
- session calendar,
- roll policy,
- rounding policy,
- missing-data behavior,
- output checksum.

## Bar builder

Bars must define:

- interval,
- timezone,
- session,
- open/high/low/close rules,
- volume,
- trade count,
- bid/ask aggregation,
- incomplete-bar behavior.

## Session compiler

Session summaries may include:

- overnight,
- London,
- NY open,
- midday,
- close,
- daily session.

The session calendar is versioned.
