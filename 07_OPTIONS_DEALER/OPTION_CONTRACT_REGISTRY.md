# Option Contract Registry

**Document ID:** `SIXEYES-OPT-CONTRACT-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

The Option Contract Registry resolves provider symbols to canonical option identity.

No options analytic may be certified without resolved contract identity.

## Required fields

```text
option_contract_id
root_symbol
underlying_instrument
underlying_contract_id
provider_symbol
exchange_symbol
option_type
strike
expiration_timestamp
last_trade_timestamp
exercise_style
settlement_style
contract_multiplier
minimum_price_increment
currency
calendar_id
series_type
is_zero_dte
specification_version
verification_status
source_references
```

## Option type

```text
CALL
PUT
```

## Series type

```text
STANDARD
WEEKLY
DAILY
QUARTERLY
END_OF_MONTH
OTHER
UNKNOWN
```

## Contract rules

- Strike is fixed precision.
- Expiration is an exact timestamp, not only a date.
- Underlying futures contract is explicit.
- Exercise and settlement styles are explicit.
- Provider symbol is never treated as canonical identity.
- Unknown or conflicting identity is quarantined.
- Continuous futures symbols cannot serve as the final underlying contract ID.

## Contract economics

Option multiplier and tick size are versioned Registry data.

They are not inferred from the root symbol.

## Expiry clock

Time to expiry is calculated from:

```text
valuation_timestamp
→ exact expiration timestamp
→ declared day-count convention
```

A calendar-date subtraction is insufficient.
