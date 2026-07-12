# Historical Capture Event Contract

**Document ID:** `SIXEYES-HIST-CAPTURE-EVENT-001`  
**Status:** `FROZEN — RC1`
## Raw capture envelope

```text
capture_event_id
source_event_id
source_class
provider_id
plugin_id
data_type
instrument
contract
exchange_timestamp
provider_timestamp
ingestion_timestamp
capture_timestamp
sequence_number
schema_version
adapter_version
payload
license_classification
correlation_id
```

## Rules

- Preserve original timestamps.
- Preserve source sequence where available.
- Payload schema is versioned.
- Secret fields are prohibited.
- Provider-native payload may be stored only where license permits.
- Deduplication uses source event ID, sequence, or deterministic fingerprint.
