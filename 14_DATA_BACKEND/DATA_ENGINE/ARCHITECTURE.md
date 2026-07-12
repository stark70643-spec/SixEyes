# SixEyes Data Engine Architecture

**Document ID:** `SIXEYES-DATA-ENGINE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Data and Backend`

---

## 1. Purpose

The Data Engine converts provider-specific live and historical inputs into canonical, validated, versioned market events and feature inputs.

It is the operational bridge between:

```text
Provider Adapters
→ Canonical Market Events
→ Historical Data Creator
→ Feature Store
→ Market Intelligence Platform
```

---

## 2. Responsibilities

- provider event intake,
- timestamp capture,
- symbol and contract resolution,
- canonical normalization,
- sequence tracking,
- duplicate detection,
- schema validation,
- value validation,
- quality-state propagation,
- session/calendar tagging,
- live publication,
- Historical Data Creator publication,
- live/replay equivalence,
- degraded-state reporting.

---

## 3. Non-responsibilities

The Data Engine does not:

- create Signals,
- approve Trades,
- set Account rules,
- infer market direction,
- store credentials,
- decide provider purchases,
- hide data gaps,
- fabricate missing events.

---

## 4. Pipeline

```text
Provider Event
→ Adapter Envelope
→ Receipt Timestamp
→ Provider Symbol Resolution
→ Canonical Contract Resolution
→ Type Parser
→ Unit Normalization
→ Timestamp Normalization
→ Sequence and Duplicate Checks
→ Structural Validation
→ Value Validation
→ Session Tagging
→ Data Quality State
→ Canonical Market Event
├── Live Event Bus
└── Historical Data Creator
```

---

## 5. Event families

```text
TRADE
QUOTE
BOOK_SNAPSHOT
BOOK_DELTA
BAR
OPEN_INTEREST
SETTLEMENT
CONTRACT_STATUS
SESSION_STATUS
OPTIONS_CHAIN
OPTIONS_ANALYTIC
NEWS_REFERENCE
ECONOMIC_EVENT_REFERENCE
```

---

## 6. Provider isolation

Provider-native fields remain inside the adapter or raw-source record.

Downstream components consume canonical events.

No downstream engine may depend on:

- Rithmic class names,
- dxFeed object types,
- MenthorQ response formats,
- World Monitor payload layout.

---

## 7. Quality state

Every canonical event has:

```text
VALID
VALID_WITH_WARNINGS
INVALID
QUARANTINED
```

Invalid events are not published as trusted market truth.

They remain auditable when retention rights permit.

---

## 8. Live and historical parity

The same normalizer, validation rules, calendar service, Instrument Registry, and feature formulas must be used for live and replay paths.

A separate simplified backtest normalizer is prohibited.

---

## 9. Failure policy

### Adapter failure

- mark affected capability degraded,
- preserve unaffected capabilities,
- alert Data Router,
- block dependent Signal activation when required.

### Sequence gap

- record gap,
- request provider recovery where available,
- mark quality warning or failure,
- inform Historical Data Creator.

### Contract-resolution failure

- quarantine event,
- do not guess contract identity,
- require mapping update.

### Calendar failure

- tag event `SESSION_UNKNOWN`,
- block session-dependent logic,
- continue raw capture.

---

## 10. Performance

Performance targets must be benchmarked on actual deployment hardware.

Correctness, ordering, and auditability take priority over unverified latency targets.
