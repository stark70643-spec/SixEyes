# Live-to-Historical Capture Pipeline

**Document ID:** `SIXEYES-HIST-LIVE-CAPTURE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Capture envelope

```text
capture_event_id
source_event_id
event_family
event_type
source_class
provider_id
plugin_instance_id
instrument
actual contract
exchange_time
provider_time
ingestion_time
capture_time
sequence_number
schema_version
adapter_version
payload_reference
payload_checksum
rights_profile_id
priority
correlation_id
```

## Event identity

Preferred idempotency key:

```text
source
+ native event ID
+ native event version
```

Fallback:

```text
source
+ event type
+ timestamp
+ sequence
+ payload checksum
```

## Checkpoint

A checkpoint records:

- source/capability,
- partition,
- last source sequence,
- last exchange/provider timestamp,
- last capture event ID,
- queue watermark,
- writer version,
- created time.

## Data-loss record

When capture loss occurs:

```text
loss_record_id
scope
start_time
end_time
affected_event_types
cause
estimated_or_known_count
recoverable
recovery_source
quality_impact
created_at
```

A data-loss record is itself critical historical data.
