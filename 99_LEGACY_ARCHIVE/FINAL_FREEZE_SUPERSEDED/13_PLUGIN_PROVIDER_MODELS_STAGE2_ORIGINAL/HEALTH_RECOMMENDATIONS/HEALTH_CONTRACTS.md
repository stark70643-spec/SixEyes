# Provider, Plugin, and AI Health Contracts

**Document ID:** `SIXEYES-HEALTH-001-LEGACY-A0660720`
**Version:** `1.0.0-candidate.1`  
**Status:** `ARCHIVED — SUPERSEDED BY FROZEN RC1`

## Health state

```text
HEALTHY
WARNING
DEGRADED
STALE
CRITICAL
FAILED
DISABLED
UNKNOWN
```

## Health snapshot fields

```text
component_id
component_type
state
observed_at
last_success_at
latency_ms
error_rate
reconnect_count
data_freshness_seconds
sequence_gap_count
quota_remaining
entitlement_state
authentication_state
capabilities_affected
markets_affected
recommended_runtime_state
human_readable_reason
```

## Rules

- Health is time-bounded.
- Stale health cannot be treated as healthy.
- A provider may be healthy overall but degraded for one capability.
- Required capability loss may mark dependent Signals NOT_TRADABLE.
- Health changes produce events and audit records.
- Health does not expose credentials or secret error details.
