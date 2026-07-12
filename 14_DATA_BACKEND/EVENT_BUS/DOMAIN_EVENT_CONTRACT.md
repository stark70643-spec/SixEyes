# Domain Event Contract

**Document ID:** `SIXEYES-EVENTS-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Event envelope

```text
event_id
event_type
event_version
occurred_at
ingested_at
processed_at
correlation_id
causation_id
source_component
aggregate_type
aggregate_id
payload
metadata
```

## Rules

- Events are immutable.
- Events are versioned.
- Consumers are idempotent.
- Correlation and causation are preserved.
- Secret values are forbidden.
- Events may be replayed.
- Ordering guarantees are scoped explicitly.
- Durable event publication uses an outbox or equivalent mechanism.
- Failed consumers use classified retries and dead-letter handling.

## Critical event families

### Signal

```text
SignalCandidateCreated
SignalValidationStarted
SignalActivated
SignalTradabilityChanged
SignalWatched
SignalIgnored
SignalSelected
SignalExpired
SignalInvalidated
SignalBlocked
SignalArchived
```

### Trade

```text
TradeConfirmationRequested
TradeConfirmed
FillRecorded
TradeStopUpdated
TradeTargetUpdated
TradePartiallyClosed
TradeClosed
TradeCancelled
TradePnLUpdated
```

### Account

```text
FundedAccountCreated
BrokerAccountCreated
FundedRulesFetched
FundedRulesEdited
FundedRulesVerified
FundedRuleChangeDetected
AccountRuleProfileActivated
AccountDecisionChanged
```

### News

```text
NewsEventIngested
NewsEventDeduplicated
NewsRiskUpdated
NewsRiskWindowStarted
NewsRiskWindowEnded
BreakingNewsDetected
```

### Historical

```text
LiveCaptureStarted
LiveCaptureDegraded
RawPartitionClosed
HistoricalCompilationStarted
HistoricalDatasetCreated
HistoricalValidationCompleted
HistoricalGapDetected
HistoricalRepairCompleted
```

### Credentials and providers

```text
CredentialCreated
CredentialTestCompleted
CredentialRotated
CredentialRevoked
PluginConnected
PluginDegraded
ProviderEntitlementMissing
ProviderRoutingChanged
AIModelFallbackActivated
```
