# Historical Data Manager Architecture

**Document ID:** `SIXEYES-HIST-MANAGER-001`  
**Version:** `2.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Responsibilities

- dataset catalog,
- provider dataset planning,
- purchase/import records,
- coverage analysis,
- rights verification,
- schema and adapter validation,
- duplicate detection,
- gap detection,
- quality scoring,
- repair orchestration,
- contract-roll policy,
- compiler orchestration,
- compaction,
- retention,
- archival,
- legal deletion,
- replay readiness,
- backtest dataset creation,
- provider comparison.

## Manager workflow

```text
Dataset request
→ capability/provider review
→ rights and entitlement review
→ import or capture-source selection
→ raw partition registration
→ normalization
→ validation
→ quality review
→ gap/duplicate assessment
→ permitted repair
→ compilation
→ manifest sealing
→ catalog registration
→ readiness decision
```

## Dataset request types

```text
IMPORT_PROVIDER_HISTORY
REGISTER_EXISTING_DATASET
COMPILE_DATASET
CREATE_REPLAY_BUNDLE
CREATE_BACKTEST_DATASET
REPAIR_DATASET
COMPACT_DATASET
ARCHIVE_DATASET
DELETE_AS_REQUIRED
COMPARE_PROVIDERS
```

## Idempotency

Import identity includes:

```text
provider
market
instrument
actual contract
data type
requested interval
schema version
adapter version
rights profile
```

Repeated requests do not create duplicate authoritative partitions.

## Coverage

Coverage records:

- requested interval,
- covered interval,
- missing intervals,
- partial intervals,
- duplicate intervals,
- overlap intervals,
- expected sessions,
- present sessions,
- session exceptions,
- expected record count where knowable,
- actual record count,
- quality by interval.

## Continuous futures

Continuous NQ/GC datasets are derived.

Every roll policy stores:

- contract selection,
- roll trigger,
- roll date,
- adjustment method,
- gap handling,
- volume/OI criteria,
- calendar version,
- policy version.

## Provider comparison

The Manager may compare providers using:

- timestamp quality,
- sequence continuity,
- depth,
- historical coverage,
- corrections,
- field availability,
- latency,
- options methodology,
- rights,
- cost,
- operational complexity.

Credentials are never part of a comparison dataset.
