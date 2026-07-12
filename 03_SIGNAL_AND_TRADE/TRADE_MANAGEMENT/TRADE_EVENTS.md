# Trade Management Domain Events

```text
TradeConfirmationStarted
TradeConfirmationCancelled
TradeConfirmationRejected
TradeCreated
TradeAwaitingEntry
TradeOpened
TradeFillRecorded
TradeEntryFillRecorded
TradeExitFillRecorded
TradePartiallyClosed
TradeClosed
TradeMarkPriceUpdated
TradePnLSnapshotCreated
TradeCostRecorded
TradeCorrectionRequested
TradeCorrectionApplied
TradeVoidedByCorrection
TradeJournalEntryCreated
TradeJournalEntryRevised
SignalTradeComparisonCreated
TradeReportGenerated
AccountStateRecomputedFromTrade
```

Events contain:

- Trade ID,
- Signal ID,
- Account ID,
- Trade version,
- idempotency key or request reference,
- causation and correlation IDs,
- event time,
- audit reference.

Large Trade payloads are referenced rather than duplicated.
