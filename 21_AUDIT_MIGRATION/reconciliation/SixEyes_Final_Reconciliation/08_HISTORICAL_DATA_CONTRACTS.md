# Historical Data Management Contracts

```text
Historical Data Management
├── Historical Data Manager
└── Historical Data Creator
```

## Historical Data Manager

- Catalog
- Imports and purchases
- Coverage
- Provenance
- Validation and quality
- Gaps and duplicates
- Repair
- Contract-roll policy
- Replay and backtest readiness
- Storage and retention

## Historical Data Creator

- Live ticks, quotes, trades, DOM, options, news, signals, Trades, account/risk state, God decisions, plugin/model health
- Full, Standard, Lightweight, and Research capture modes
- Daily compilation
- Dataset registration

## Storage layers

```text
RAW
→ NORMALIZED
→ VALIDATED
→ COMPILED
→ CATALOGUED
```

## Source separation

```text
Provider Historical Data
SixEyes Live-Captured Historical Data
SixEyes Derived Historical Data
```

These sources never overwrite one another.

Every dataset stores:

- Source and provider
- Instrument and contract
- Contract-roll policy
- Schema, adapter, and calculation versions
- Coverage and record count
- Quality and gap status
- Checksum
- License classification
- Storage location
