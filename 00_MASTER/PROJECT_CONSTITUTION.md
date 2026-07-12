# SixEyes v3 Project Constitution

**Document ID:** `SIXEYES-CONSTITUTION-003`  
**Version:** `3.0.0-candidate.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Master Governance`  
**Supersedes:** `TDS-001 Chapter 1 v1.0`, legacy project foundation documents  
**Primary markets:** `NQ`, `GC`

---

## 1. Constitutional purpose

SixEyes is a personal-use market-intelligence, research, Signal, and manual Trade-management terminal focused exclusively on NQ and GC.

SixEyes exists to:

- observe market conditions,
- transform data into explainable intelligence,
- generate a small number of high-quality Signals,
- validate every actionable Signal against News Risk and the selected Account,
- allow the user to decide whether to create a Trade,
- track actual fills and PnL,
- learn from theoretical Signal outcomes and real Trade outcomes separately,
- preserve evidence, history, and decisions for future research.

SixEyes is not an autonomous trading system.

---

## 2. Permanent non-execution boundary

No SixEyes subsystem may:

- place an order,
- route an order to a broker,
- submit an exchange message,
- confirm a Trade on behalf of the user,
- modify an open position automatically,
- move a stop automatically,
- change a target automatically,
- close a Trade automatically,
- add to a position automatically,
- bypass account, risk, news, security, or licensing rules.

The system may recommend, calculate, explain, alert, warn, and prepare a user-confirmation form.

The human user remains the final authority for Trade creation and live Trade changes.

---

## 3. Canonical Signal rule

```text
SIGNAL GENERATED
≠ ACTIVE SIGNAL
≠ TRADE TAKEN
```

A generated candidate is not tradable.

A Signal is fired only when:

```text
lifecycle_status = ACTIVE
tradability_status = TRADABLE
```

Only an `ACTIVE + TRADABLE` Signal may display `TAKE TRADE`.

---

## 4. Signal lifecycle

### 4.1 Lifecycle state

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

### 4.2 Tradability state

```text
TRADABLE
NOT_TRADABLE
CONSUMED
```

### 4.3 User action state

```text
NONE
WATCHING
TAKEN
IGNORED
```

These dimensions are separate and must not be collapsed into one status field.

---

## 5. Expiry constitution

When a valid expiry condition becomes true:

```text
ACTIVE + TRADABLE
→ EXPIRED + NOT_TRADABLE
```

The system must:

- disable `TAKE TRADE`,
- remove the Signal from the active tradable queue,
- record `expired_at`,
- record `expiry_reason`,
- preserve the Signal in history,
- continue theoretical outcome tracking,
- prevent reuse of the expired Signal for a new Trade.

Expiry does not automatically close an already-confirmed Trade.

A new validated Signal is required for a new entry after expiry.

---

## 6. Full fired-Signal requirement

Every fired Signal must include:

- Signal identity,
- instrument and direction,
- strategy, Genome, Campaign, and tier,
- creation and activation timestamps,
- entry zone,
- current price,
- maximum chase price,
- entry window,
- stop,
- stop distance,
- structural invalidation,
- stop-placement reason,
- TP1 at 1:1,
- TP2 at 1:2,
- target allocation,
- selected Account,
- Account type,
- provider and variant,
- rule-profile version,
- suggested and maximum contracts,
- risk per contract,
- total risk,
- daily loss remaining,
- drawdown remaining,
- trades remaining,
- daily PnL,
- Account decision,
- News Risk,
- relevant event,
- event time,
- active risk window,
- NQ and GC relevance,
- expected volatility,
- source confidence,
- technical context,
- market structure,
- regime,
- liquidity,
- order flow,
- volatility,
- session,
- multi-timeframe alignment,
- options/dealer context or degraded state,
- God Score,
- confidence components,
- conflict score,
- negative evidence,
- final actionability,
- why the Signal exists,
- why now,
- why this entry,
- why this stop,
- why these targets,
- remaining risks,
- data/provider/plugin health,
- expiry timestamp,
- countdown,
- price-expiry levels,
- session cutoff,
- expiry reasons,
- available user actions.

A fired Signal is incomplete if any mandatory field is missing without an explicit degraded-state reason.

---

## 7. Trade constitution

A Trade exists only after:

```text
ACTIVE + TRADABLE Signal
→ User selects Account
→ User clicks TAKE TRADE
→ User enters actual position details
→ Account / News / Risk / R:R validation passes
→ User confirms
→ Trade record is created
```

A Trade record stores actual details rather than copying suggested values blindly.

Required Trade fields include:

- Trade ID,
- source Signal ID,
- Account ID,
- actual entry,
- fills,
- contracts,
- actual stop,
- actual TP1,
- actual TP2,
- partial exits,
- commissions,
- exchange fees,
- slippage,
- realized PnL,
- unrealized PnL,
- exit reason,
- user-approved modifications,
- final outcome.

---

## 8. Reward-to-risk constitution

SixEyes supports only:

```text
1:1
1:2
```

A proposed or actual position with reward-to-risk below 1:1 is blocked.

The Instrument Registry is the authority for:

- tick size,
- tick value,
- point value,
- contract multiplier,
- allowed contract variants.

No frontend component may hard-code these values.

---

## 9. Account constitution

```text
ACCOUNT MANAGEMENT
├── FUNDED ACCOUNTS
└── BROKER ACCOUNTS
```

Every actionable Signal is Account-specific.

### Funded Accounts

Funded Account rules are:

- source-backed,
- versioned,
- reviewable,
- user-editable,
- user-confirmed,
- change-detected,
- auditable.

The Free-Tier Funded Account Rules AI may research public rules, but it cannot activate or silently change them.

### Broker Accounts

Broker Accounts store masked identity, connection status, balance/margin context, permissions, and user-defined risk limits.

All credentials remain in the Credential Vault.

---

## 10. News constitution

Every fired Signal contains News Risk.

World Monitor is one source inside a multi-source News Intelligence architecture.

No single aggregator is treated as absolute truth.

Critical or unknown News Risk around a major event may:

- delay activation,
- block activation,
- expire a new-entry Signal,
- produce an active-Trade warning.

News Intelligence may not close or modify a Trade automatically.

---

## 11. Historical data constitution

```text
Historical Data Management
├── Historical Data Manager
└── Historical Data Creator
```

These systems are separate.

Historical sources remain distinct:

```text
Provider Historical Data
SixEyes Live-Captured Historical Data
SixEyes Derived Historical Data
```

They never overwrite one another.

Raw data is immutable where licensing and retention rights permit.

Derived data is versioned, reproducible, attributable, and checksummed.

---

## 12. God Engine constitution

God Engine may:

- synthesize certified evidence,
- evaluate engine trust,
- detect conflict and drift,
- govern final Signal activation,
- recommend research changes,
- supervise engine evolution inside isolated research campaigns.

God Engine may not:

- override hard account blocks,
- override hard risk blocks,
- override security or licensing blocks,
- access credentials,
- create a Trade,
- modify a Trade,
- silently promote research changes to production.

Production promotion requires evidence, validation, approval, monitoring, and rollback.

---

## 13. Security constitution

Credentials must:

- enter through authenticated backend APIs,
- use TLS in transit,
- use authenticated encryption at rest,
- be decrypted only in restricted backend execution,
- never be returned in full,
- never be stored in browser storage,
- never be logged,
- never be included in exports or ZIP archives,
- never be sent to AI models,
- support versioning, rotation, testing, revocation, and audit.

Hard security and licensing decisions fail closed.

---

## 14. Provider and AI neutrality

Domain engines depend on canonical capabilities, not vendor SDKs.

Provider and AI integrations use:

- registries,
- capability records,
- adapters,
- health monitors,
- routers,
- fallbacks,
- licensing records,
- cost records,
- credential references.

No provider or AI model is hard-coded as permanent architecture.

---

## 15. Theme constitution

The active design authority is:

```text
Dark purple foundation
Lime-green primary highlights
Original SixEyes identity
Large, bold, readable typography
```

The legacy cyan/blue theme is superseded.

Color must never be the only status indicator.

---

## 16. Change control

A constitutional change requires:

1. written proposal,
2. impact analysis,
3. affected contract list,
4. migration plan,
5. test plan,
6. rollback plan,
7. user approval,
8. versioned superseding document.

Legacy documents remain preserved and unchanged.
