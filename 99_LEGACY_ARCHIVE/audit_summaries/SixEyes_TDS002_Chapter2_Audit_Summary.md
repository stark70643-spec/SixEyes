# SixEyes Legacy Audit — TDS-002 Chapter 2 Summary

## Scope completed

- Volumes audited: **13** (`Volume-A` through `Volume-M`)
- Section files scanned and classified: **220**
- Combined size: **152264 lines / 397378 words**

## Chapter 2 architecture map

```text
A  Market Acquisition / Sensor Network
B  Provider Framework
C  Acquisition Pipeline
D  Market Feature Pipeline
E  Market State
F  Market Context
G  Market Memory
H  Market DNA
I  Market Knowledge Graph
J  Institutional Intelligence
K  Signal Generation
L  Signal Status, Freshness, Expiry, Invalidation
M  Risk Management
```

## Strongest legacy material

- Provider abstraction and Rithmic adapter architecture
- Canonical acquisition and normalization pipeline
- Deterministic replay across every stage
- Feature, state, context, memory, DNA, graph, and institutional intelligence separation
- Signal candidate generation and certification
- Explicit signal freshness, expiry, and invalidation
- Detailed risk-envelope modeling
- Lineage, versioning, validation, certification, events, tests, and replay throughout

## Major current gaps verified by corpus scan

- `World Monitor`: **0 mentions**
- `MenthorQ`: **0 mentions**
- `TAKE TRADE`: **0 mentions**
- `tradable`: **0 mentions**
- News-related text: **0 mentions**
- Account-related text: **17 mentions**, mostly incidental rather than a funded/broker account system

This confirms that Chapter 2 predates:

- News Intelligence and News Risk
- ACTIVE-only tradability
- Manual Signal-to-Trade selection
- Funded and Broker Accounts
- Funded Account Rules AI
- Credential Vault as the secret authority
- Provider Cost/License/Procurement architecture
- Historical Data Creator
- Full fired-signal terminal details
- Actual Trade, fills, partial exits, and PnL

## Critical signal decision

Volume L contains valuable expiry and invalidation architecture and should be retained.

Its state model must be superseded by:

```text
FORMING
VALIDATING
ACTIVE
EXPIRED
INVALIDATED
BLOCKED
RESEARCH_ONLY
ARCHIVED
```

Only:

```text
ACTIVE + TRADABLE
```

is fired and tradable.

On expiry:

```text
ACTIVE + TRADABLE
→ EXPIRED + NOT_TRADABLE
```

The signal remains stored for research and theoretical outcome analysis.

## Theme authority

The current dark-purple/lime-green theme with large bold typography remains authoritative.

Chapter 2 is a backend/domain architecture and does not restore any legacy UI theme.

## Freeze finding

The many Volume acceptance/freeze summaries are valuable design checkpoints but are no longer current freezes. They must be retained as legacy evidence and replaced by reconciled versioned freezes after the complete audit.
