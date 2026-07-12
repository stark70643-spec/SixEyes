# Runtime Control States

**Document ID:** `SIXEYES-RUNTIME-STATES-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
```text
HEALTHY
DEGRADED
PAUSED
BLOCKED
HALTED
QUARANTINED
FROZEN
UNKNOWN
```

## Meanings

### HEALTHY

Normal approved operation.

### DEGRADED

Approved reduced capability with visible warnings and declared policy.

### PAUSED

New work is temporarily not accepted. Existing safe processing may drain.

### BLOCKED

Specific action or capability is forbidden.

### HALTED

Immediate stop of applicable new processing.

### QUARANTINED

Isolated because integrity or safety is uncertain.

### FROZEN

No change is permitted except approved emergency control.

### UNKNOWN

State cannot be determined. Production use follows fail-closed policy.

## Precedence

Most restrictive applicable scope wins:

```text
FROZEN / QUARANTINED / HALTED / BLOCKED
→ PAUSED
→ DEGRADED
→ HEALTHY
```

Exact FROZEN/QUARANTINED/HALTED ordering is policy-specific because their operational meanings differ.

## Scope

```text
GLOBAL
ENVIRONMENT
MARKET
DOMAIN
CAPABILITY
COMPONENT
PROVIDER
PLUGIN
MODEL
DATASET
STRATEGY
ACCOUNT
SIGNAL_PIPELINE
SIGNAL
```

## Trade boundary

Runtime Control never automatically closes or changes an open Trade.
