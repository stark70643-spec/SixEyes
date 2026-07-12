# Canonical Signal, Trade, Account, and News Contracts

## Signal dimensions

### Lifecycle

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

### Tradability

```text
TRADABLE
NOT_TRADABLE
CONSUMED
```

### User action

```text
NONE
WATCHING
TAKEN
IGNORED
```

## Fired signal

A fired signal is exactly:

```text
lifecycle_status = ACTIVE
tradability_status = TRADABLE
```

Only fired signals may show `TAKE TRADE`.

## Required fired-signal fields

- Signal ID, instrument, direction, strategy, Genome, campaign, tier
- Created and activated timestamps
- Suggested entry, entry zone, current price, maximum chase, entry window
- Stop, distance, tick distance, structural invalidation, placement reason
- TP1 at 1:1 and TP2 at 1:2
- Selected funded/broker account, provider, variant, and rule-profile version
- Suggested/max contracts, risk per contract, total risk
- Daily loss remaining, drawdown remaining, trades remaining, daily PnL
- Account decision and rule checks
- News Risk, event, time, risk window, relevance, freshness, source confidence, action
- Market structure, trend, regime, liquidity, order flow, volatility, session, timeframe alignment
- Options/dealer context or explicit unavailable/degraded state
- God Score, confidence breakdown, conflict, negative evidence, final decision
- Why direction, why now, why entry, why stop, why targets
- Remaining risks and invalidation
- Provider/plugin status, latency, freshness, and degraded components
- Expiry time, countdown, price-expiry levels, session cutoff, and expiry rules
- TAKE TRADE, WATCH, IGNORE, FULL ANALYSIS

## Expiry

```text
ACTIVE + TRADABLE
→ EXPIRED + NOT_TRADABLE
```

Effects:

- Disable TAKE TRADE
- Remove from tradable queue
- Record `expired_at` and `expiry_reason`
- Preserve Signal history
- Continue theoretical outcome
- Do not automatically close an existing Trade

## Trade

A Trade contains:

- Trade ID and source Signal ID
- Selected Account ID
- Actual entry and fills
- Quantity/contracts
- Actual stop and targets
- Partial exits
- Commissions, exchange fees, and slippage
- Realized and unrealized PnL
- User-approved modifications
- Exit reason and final state

## Accounts

Funded Accounts store versioned provider/variant rule profiles, source evidence, user edits, and overrides.

Broker Accounts store masked identity, connection, balance/margin context, permissions, and user-defined risk limits.

## News Risk

```text
NONE
LOW
MODERATE
HIGH
CRITICAL
UNKNOWN
```

Critical or unknown risk around major events may block or expire new-entry signals.

News Risk may generate active-Trade warnings but cannot modify the Trade automatically.
