# Historical Data Creator Architecture

**Document ID:** `SIXEYES-HIST-CREATOR-001`  
**Version:** `2.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

Continuously capture SixEyes live operation and produce a long-term SixEyes-owned research archive, subject to source rights.

## Capture modes

```text
FULL
STANDARD
LIGHTWEIGHT
RESEARCH
EMERGENCY_MINIMUM
```

### FULL

Trades, quotes, depth, options, News, intelligence, Signals, Trades, Account/Risk, Governance, health, and reference changes.

### STANDARD

Trades, quotes, selected depth, options snapshots, News, intelligence, Signals, Trades, Account/Risk.

### LIGHTWEIGHT

Bars, selected features, Signals, Trades, News Risk, Account/Risk, Governance decisions.

### RESEARCH

Named Campaign-specific capture.

### EMERGENCY_MINIMUM

Preserves critical state when storage or providers degrade:

- Signal lifecycle,
- Trade/fill events,
- Account/Risk decisions,
- News Risk,
- God decisions,
- runtime directives,
- loss-window records.

## Capture workflow

```text
Live event
→ capture-policy match
→ rights check
→ canonical envelope
→ priority queue
→ partition writer
→ checkpoint
→ partition close
→ checksum
→ raw partition manifest
→ dataset registration
→ downstream normalization/validation
```

## Delivery guarantee

```text
AT_LEAST_ONCE_CAPTURE
+
IDEMPOTENT_EVENT_ID
+
DETERMINISTIC_DEDUPLICATION
```

Exactly-once capture is not claimed without end-to-end proof.

## Priority

### Critical

- Signal lifecycle and fired payload,
- Trade confirmation and fills,
- Account Rule and Risk decisions,
- News Risk,
- God decision,
- Governance and runtime directives,
- data-loss records.

### High

- trades,
- quotes,
- depth,
- options,
- News events,
- Market State and Context.

### Normal

- derived features,
- diagnostics,
- UI telemetry permitted by policy.

## Backpressure

When storage slows:

1. expose queue depth,
2. preserve critical events,
3. reduce lower-priority capture,
4. rotate bounded buffers,
5. declare data-loss risk,
6. record exact loss window,
7. never pretend coverage is complete.

## Restart recovery

- load latest checkpoint,
- verify open partition,
- quarantine incomplete partition when necessary,
- resume from provider sequence or timestamp,
- reconcile duplicate replay,
- record unrecoverable gap.
