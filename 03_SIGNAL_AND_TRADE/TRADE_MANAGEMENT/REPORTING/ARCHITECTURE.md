# Trade Reporting Architecture

**Document ID:** `SIXEYES-TRADE-REPORT-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Reporting periods

```text
DAILY
WEEKLY
MONTHLY
CUSTOM
```

## Report dimensions

- Account,
- Funded versus Broker,
- provider/program/variant,
- NQ versus GC,
- Strategy and version,
- Genome,
- setup family,
- session,
- direction,
- News state,
- options regime,
- result,
- rule adherence,
- execution classification.

## Core metrics

- Trades confirmed,
- Trades closed,
- open Trades,
- wins,
- losses,
- breakeven,
- win rate,
- gross PnL,
- net PnL,
- fees,
- slippage,
- average win,
- average loss,
- payoff ratio,
- expectancy,
- profit factor,
- maximum drawdown,
- maximum loss streak,
- average R,
- median R,
- MFE,
- MAE,
- target hit rates,
- stop hit rate,
- late-entry rate,
- early-exit rate,
- Signal-to-Trade conversion,
- expired Signals not taken,
- execution-quality distribution.

## Account metrics

- starting balance,
- ending balance,
- daily loss usage,
- drawdown usage,
- Trades used,
- profit-lock events,
- rule warnings,
- breaches.

## Signal comparison

Reports keep separate:

```text
theoretical Signal performance
actual Trade performance
execution difference
```

## Open Trade handling

Open Trades are shown separately.

Realized reports do not treat unrealized PnL as realized.

An estimated-equity view may include unrealized values and must be labeled.

## Reproducibility

Every report stores:

- query period and timezone,
- included Trade IDs,
- included Signal IDs,
- PnL methodology,
- Instrument Registry versions,
- report schema/version,
- generated time,
- data-quality warnings.

## Export

Allowed formats may include CSV, JSON, PDF, and frontend views.

Exports must preserve user isolation and redact secrets.
