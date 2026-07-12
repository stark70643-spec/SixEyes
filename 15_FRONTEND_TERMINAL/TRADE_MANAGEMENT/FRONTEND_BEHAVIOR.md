# Trade Management Frontend Behavior

**Document ID:** `SIXEYES-UI-TRADE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Theme

- dark-purple foundation,
- lime-green primary highlights,
- large bold readable typography,
- high contrast,
- original SixEyes identity.

## Views

- Active Trades,
- Trade detail,
- Record entry fill,
- Record partial exit,
- Close Trade,
- PnL breakdown,
- Signal comparison,
- Journal,
- Reports,
- Corrections.

## Trade card

Show:

- instrument and contract,
- LONG/SHORT,
- Account,
- open quantity,
- average entry,
- current mark,
- unrealized PnL,
- realized PnL,
- net PnL,
- stop and targets,
- Signal state,
- News Risk,
- Account buffers,
- provider/data freshness,
- last update.

## Fill form

Require:

- fill type,
- quantity,
- price,
- time,
- source,
- fee categories,
- exit reason for exits,
- notes.

Show remaining quantity before commit.

## Partial exit preview

Before commit show:

- quantity exiting,
- quantity remaining,
- realized gross PnL,
- allocated entry costs,
- exit costs,
- realized net PnL,
- new Trade state.

## Manual-only statement

Every record screen makes clear:

```text
This records activity in SixEyes.
It does not send an order to a broker.
```

## Corrections

Corrections never appear as destructive delete.

The UI shows original, correction, and replacement lineage.

## Accessibility

- keyboard navigable,
- large interactive targets,
- text labels for status,
- no color-only PnL meaning,
- screen-reader summaries,
- reduced-motion support.
