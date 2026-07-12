# Relational Schema Blueprint

**Document ID:** `SIXEYES-DATA-DB-SCHEMA-001`  
**Status:** `FROZEN — RC1`
## Signals

```text
signals
- id
- signal_id
- instrument
- direction
- strategy_id
- genome_id
- campaign_id
- tier
- lifecycle_status
- tradability_status
- user_action_status
- created_at
- activated_at
- expires_at
- expired_at
- expiry_reason
- already_taken
- final_decision
- schema_version
```

Signal status changes also write to `signal_status_history`.

## Trades

```text
trades
- id
- trade_id
- signal_id
- account_id
- instrument
- direction
- state
- actual_entry
- contracts
- actual_stop
- actual_tp1
- actual_tp2
- commission
- exchange_fees
- slippage_cost
- realized_pnl
- unrealized_pnl
- opened_at
- closed_at
- exit_reason
- schema_version
```

Every fill is stored separately.

## Funded rule profiles

```text
funded_rule_profiles
- id
- profile_id
- account_id
- provider
- variant
- version
- status
- effective_from
- effective_to
- source_count
- confidence
- user_verified_at
- supersedes_profile_id
```

Rule fields are stored in typed columns where stable and in a versioned rule-field table for provider-specific extensions.

## Credential references

Application tables store only `credential_id`.

They never store plaintext or encrypted secret payloads outside the Vault tables.

## Outbox

```text
outbox_events
- id
- event_id
- aggregate_type
- aggregate_id
- event_type
- event_version
- payload_json
- headers_json
- created_at
- available_at
- published_at
- attempt_count
- last_error
- status
```

## Idempotency

```text
idempotency_keys
- id
- key_hash
- scope
- request_fingerprint
- response_reference
- created_at
- expires_at
- status
```

The raw client key is not persisted when a secure hash is sufficient.
