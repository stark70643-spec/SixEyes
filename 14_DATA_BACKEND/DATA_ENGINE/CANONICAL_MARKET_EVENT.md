# Canonical Market Event Contract

**Document ID:** `SIXEYES-DATA-EVENT-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Base envelope

```text
market_event_id
event_type
instrument
contract_id
exchange_timestamp
provider_timestamp
ingestion_timestamp
processing_timestamp
provider_id
plugin_id
provider_sequence
canonical_sequence
schema_version
adapter_version
quality_state
quality_warnings
session_id
trading_date
correlation_id
```

## Trade fields

```text
price
quantity
aggressor_side
trade_condition
exchange_trade_id
```

## Quote fields

```text
bid_price
bid_size
ask_price
ask_size
quote_condition
```

## Book fields

```text
side
price
size
level
operation
book_sequence
```

## Rules

- Instrument and contract are mandatory.
- Prices must align to the Instrument Registry tick.
- Negative quantity is invalid.
- Bid above ask is invalid unless an explicitly supported crossed-market condition exists.
- Original timestamps are preserved.
- Missing aggressor side remains UNKNOWN.
- Provider-derived fields are labeled.
- Unknown fields cannot silently become authoritative metadata.
