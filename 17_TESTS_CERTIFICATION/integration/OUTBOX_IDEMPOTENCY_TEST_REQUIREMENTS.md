# Outbox and Idempotency Integration Test Requirements

Required future executable tests:

- aggregate update and outbox insert commit together,
- transaction rollback removes both,
- repeated publisher attempts do not duplicate consumer effects,
- duplicate TAKE TRADE request creates one Trade,
- duplicate FillRecorded event does not double PnL,
- SignalExpired event cannot leave Signal TRADABLE,
- consumer crash after side effect is recovered by idempotency,
- dead-letter records preserve error category and payload reference,
- secret fields are rejected from event payloads.
