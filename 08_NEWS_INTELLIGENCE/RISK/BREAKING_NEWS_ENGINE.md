# Breaking News Engine

**Document ID:** `SIXEYES-NEWS-BREAKING-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Breaking criteria

A candidate breaking event may be detected from:

- high-authority urgent source,
- multiple independent sources,
- rapid source-volume acceleration,
- official emergency notice,
- verified infrastructure/cyber alert,
- major geopolitical development.

## 2. Breaking states

```text
CANDIDATE
DEVELOPING
CORROBORATED
OFFICIALLY_CONFIRMED
CONFLICTED
RETRACTED
RESOLVED
```

## 3. Latency versus verification

The system may issue an early:

```text
risk_level = UNKNOWN or HIGH
recommended_action = REVIEW_REQUIRED or BLOCK_NEW_ENTRY
```

while verification is incomplete.

It must not claim the event is confirmed.

## 4. Burst control

Repeated copies do not produce repeated independent alerts.

The event cluster governs alerting.

## 5. Update policy

Material updates include:

- official confirmation,
- change in severity,
- new affected geography,
- correction,
- retraction,
- material NQ/GC relevance change,
- risk-window extension.

## 6. Trade warning

A confirmed Trade may receive a warning card and journal system entry.

No automatic position change occurs.

## 7. False positive handling

False or retracted events remain in history with:

- original alert time,
- source chain,
- retraction time,
- impact on Signals,
- Failure Memory reference.
