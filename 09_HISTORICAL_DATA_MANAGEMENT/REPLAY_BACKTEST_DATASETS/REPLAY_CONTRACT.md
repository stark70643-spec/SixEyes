# Historical Replay Bundle Contract

**Document ID:** `SIXEYES-HIST-REPLAY-001`  
**Version:** `2.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

Reconstruct what SixEyes knew and could have known at historical time.

## Bundle contents

```text
replay_bundle_id
instrument
actual contracts
start_time
end_time
clock_mode
dataset_manifest_ids
reference_dataset_ids
policy_versions
schema_versions
adapter_versions
compiler_versions
formula_versions
roll_policy_version
calendar_version
model_response_fixture_ids
source_health_dataset_ids
quality_report_ids
ordering_policy
rights_profile_ids
bundle_checksum
created_at
```

## Clock modes

```text
REAL_TIME
ACCELERATED
STEP
EVENT_DRIVEN
```

## No future leakage

Replay cannot expose:

- event before source first-seen time,
- News correction before correction time,
- revised economic value at initial release,
- current Account rule at historical time,
- future contract roll,
- final Signal outcome before it occurred,
- future Trade fill,
- current provider health,
- current model response.

## AI-dependent features

Use:

- stored historical response,
- deterministic fixture,
- approved local replay model,
- or disabled feature.

## Ordering

Replay ordering is versioned and stored.

## Sealing

A replay bundle becomes usable only after:

- all manifests READY or allowed READY_WITH_WARNINGS,
- checksums valid,
- rights permit replay,
- no critical quality failure,
- bundle checksum created.
