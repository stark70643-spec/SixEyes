# SixEyes Historical Data Management Architecture

**Document ID:** `SIXEYES-HIST-ARCH-001`  
**Version:** `2.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Historical Data Management`

---

## 1. Purpose

Historical Data Management creates, imports, validates, catalogs, compacts, retains, and replays the long-term evidence required for:

- NQ and GC replay,
- backtesting,
- Market Memory,
- MarketDNA,
- Strategy and Genome research,
- options and dealer studies,
- News reaction studies,
- Signal and Trade outcome analysis,
- Account and Risk review,
- provider comparison,
- God Engine audit and replay,
- failure analysis,
- future SixEyes-owned historical datasets.

---

## 2. Canonical subsystem split

```text
HISTORICAL DATA MANAGEMENT
├── Historical Data Manager
└── Historical Data Creator
```

### Historical Data Manager

Governs datasets that already exist, are purchased, imported, compiled, repaired, cataloged, retained, or archived.

### Historical Data Creator

Continuously captures SixEyes live operation and converts it into SixEyes-owned historical datasets, subject to rights and retention policy.

The Manager and Creator share contracts but remain operationally separate.

---

## 3. Canonical data layers

```text
RAW
→ NORMALIZED
→ VALIDATED
→ DERIVED
→ COMPILED
→ REPLAY_BUNDLE
```

### RAW

Provider-native or SixEyes-captured evidence.

- immutable where legally permitted,
- original timestamps preserved,
- original identifiers preserved,
- no analytical rewriting.

### NORMALIZED

Canonical SixEyes schemas.

- UTC-normalized time,
- actual contract identity,
- canonical field names,
- provider quirks isolated,
- raw lineage preserved.

### VALIDATED

Normalized data with:

- structural checks,
- sequence checks,
- gap scans,
- duplicate scans,
- timestamp checks,
- quality score,
- warnings and failures.

### DERIVED

Deterministic or model-assisted analytics such as:

- bars,
- sessions,
- market features,
- options analytics,
- News relevance,
- Signal outcomes,
- PnL snapshots.

Derived records never replace source evidence.

### COMPILED

Research-ready datasets assembled from one or more validated sources under an explicit compilation specification.

### REPLAY_BUNDLE

A sealed, time-aware package that reconstructs what SixEyes knew at historical decision time.

---

## 4. Historical source classes

```text
PROVIDER_HISTORICAL
SIXEYES_LIVE_CAPTURED
SIXEYES_DERIVED
IMPORTED_USER_DATA
OFFICIAL_REFERENCE_DATA
```

Source classes never overwrite one another.

A compiled dataset may combine sources only through explicit lineage.

---

## 5. Canonical dataset families

```text
MARKET_DATA
OPTIONS_DATA
NEWS_DATA
INTELLIGENCE_DATA
SIGNAL_DATA
TRADE_DATA
ACCOUNT_RISK_DATA
GOVERNANCE_RUNTIME_DATA
SYSTEM_HEALTH_DATA
REFERENCE_DATA
```

NQ and GC use actual futures contracts as the primary identity.

Continuous contracts are derived datasets with versioned roll policy.

---

## 6. Core artifacts

```text
HistoricalDataset
DatasetManifest
PartitionManifest
LineageManifest
CaptureCheckpoint
DataQualityReport
GapRecord
RepairRecord
CompilationSpecification
CompactionJob
RetentionDecision
ReplayBundle
BacktestDataset
```

---

## 7. Evidence invariants

- raw and normalized data are separate,
- provider historical and SixEyes-captured data are separate,
- actual contracts are preserved,
- continuous contracts are derived,
- corrections create new versions,
- every dataset has a manifest and checksum,
- every partition has a checksum,
- critical quality failure prevents READY,
- missing data is explicit,
- no missing tick, quote, DOM state, option event, News event, Signal, or Trade is silently invented,
- future knowledge is excluded from replay.

---

## 8. Licensing and rights

Every dataset and partition records:

- ingest rights,
- storage rights,
- retention rights,
- derived-data rights,
- replay rights,
- export rights,
- redistribution rights,
- deletion obligations.

Unknown rights fail closed for the affected operation.

---

## 9. Readiness states

```text
DRAFT
INGESTING
NORMALIZING
VALIDATING
QUALITY_REVIEW
REPAIR_REQUIRED
COMPILING
READY
READY_WITH_WARNINGS
RESTRICTED
FAILED
ARCHIVED
DELETION_REQUIRED
```

Consumers must check readiness and rights before use.

---

## 10. Determinism

Identical:

- raw inputs,
- schemas,
- adapters,
- compiler versions,
- formula versions,
- contract-roll policies,
- calendars,
- configuration,

must produce identical canonical output and checksums.

---

## 11. Ownership boundary

Historical Data Management stores and reconstructs evidence.

It does not:

- approve Signals,
- create Trades,
- alter Account rules,
- change deterministic Risk,
- modify credentials,
- route orders,
- invent historical facts.
