# SixEyes Final Reconciliation and Canonical Merge Plan

## Status

```text
Reconciliation ID : SIXEYES-RECON-001
Architecture      : SixEyes v3 Candidate
Status            : READY FOR USER REVIEW AND FREEZE
```

This is the first complete reconciliation of:

- **412 legacy documents**
- **395 files in the current architecture package**
- **133 indexed components**
- All completed legacy audit stages

## Verified legacy coverage

- Architecture Volumes 1–16
- Software Architecture Bible Parts 1–5
- TDS-001 Chapters 1–12
- TDS-002 Chapter 1
- TDS-002 Chapter 2 Volumes A–M
- TDS-002 Chapter 3 Volumes A–D
- Chapter 3 frozen-package duplicates

## Permanent decisions

### Theme

The only current visual authority is:

```text
Dark purple foundation
Lime-green highlights
Original SixEyes visual identity
Large, bold, readable typography
```

The legacy cyan/blue theme remains archived and superseded.

### Signal lifecycle

```text
SIGNAL GENERATED
≠ ACTIVE SIGNAL
≠ TRADE TAKEN
```

Only:

```text
ACTIVE + TRADABLE
```

is a fired signal and may show `TAKE TRADE`.

On expiry:

```text
ACTIVE + TRADABLE
→ EXPIRED + NOT_TRADABLE
```

An expired signal remains in history for theoretical outcome analysis.

### Full fired-signal requirement

A fired signal must contain identity, setup, entry, stop, TP1/TP2, selected account, contract sizing, News Risk, market/options evidence, God Engine evidence, negative evidence, provider health, invalidation, expiry conditions, and user actions.

### Trade authority

A Trade exists only after:

```text
ACTIVE + TRADABLE Signal
→ User TAKE TRADE
→ Actual position details
→ Account / News / Risk / R:R revalidation
→ User confirmation
→ Trade record
```

No component may place, close, or modify a live position automatically.

### Accounts

```text
Account Management
├── Funded Accounts
└── Broker Accounts
```

Signals are account-specific. Funded rules are versioned, editable, sourced, and user-confirmed.

### Historical data

```text
Historical Data Management
├── Historical Data Manager
└── Historical Data Creator
```

Provider history, SixEyes live-captured history, and SixEyes-derived history remain separate.

### News

World Monitor is one plugin inside a multi-source News Intelligence system. Every fired signal contains News Risk.

### God Engine

God Engine supervises, synthesizes evidence, scores engine trust, and proposes evolution. It cannot override hard deterministic risk/account/security/license blocks or create a Trade.

## File disposition result

All **412 legacy documents** now have a migration action and canonical destination.

The current architecture package also contains short-form concept files and starter code stubs. These are retained as requirements, but they must be expanded before implementation.

## Immediate next step

After user approval, generate the **SixEyes v3 Master Repository scaffold** and begin canonical file construction in dependency order.
