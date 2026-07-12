# SixEyes Instrument Registry

**Document ID:** `SIXEYES-DATA-INSTRUMENT-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Data Engine`  
**Primary markets:** `NQ`, `GC`

---

## 1. Purpose

The Instrument Registry is the single source of truth for instrument identity, contract economics, tick conversion, contract lifecycle, price precision, and exchange-calendar references.

No frontend, Signal, Trade, Risk, Strategy, or PnL component may hard-code instrument economics.

---

## 2. Canonical instrument fields

```text
instrument_id
root_symbol
display_name
exchange
product_group
currency
quote_unit
contract_unit
contract_multiplier
minimum_price_increment
tick_value
point_value
price_decimal_places
quantity_unit
settlement_type
contract_month_pattern
calendar_id
roll_policy_id
active
effective_from
effective_to
specification_version
verification_status
verified_at
source_references
```

---

## 3. Current verified NQ contract economics

```text
Root symbol: NQ
Product: E-mini Nasdaq-100 Futures
Exchange group: CME
Contract multiplier: $20 × Nasdaq-100 Index
Minimum price increment: 0.25 index points
Tick value: $5.00
Point value: $20.00
```

Official verification source:

- CME Group — E-mini Nasdaq-100 Futures Contract Specifications
- Verified for this candidate registry on 2026-07-11

The live Registry must periodically re-verify exchange specifications. A document value is not a permanent substitute for the exchange specification.

---

## 4. Current verified GC contract economics

```text
Root symbol: GC
Product: COMEX Gold Futures
Exchange group: COMEX / CME Group
Contract unit: 100 troy ounces
Minimum price increment: $0.10 per troy ounce
Tick value: $10.00
Point value: $100.00
```

Official verification sources:

- CME Group — Gold Futures Contract Specifications
- COMEX Rulebook Chapter 113 — Gold Futures
- Verified for this candidate registry on 2026-07-11

The live Registry must periodically re-verify exchange specifications.

---

## 5. Price and tick conversions

For any instrument:

```text
tick_count = price_distance / minimum_price_increment
price_distance = tick_count × minimum_price_increment
money_per_contract = tick_count × tick_value
money_per_contract = price_distance × point_value
```

All conversions must validate that the price distance is aligned to the minimum increment within the configured numeric tolerance.

---

## 6. Contract identity

A futures contract identity must contain:

```text
root_symbol
contract_month
contract_year
exchange_symbol
provider_symbol
canonical_contract_id
first_trade_date
last_trade_date
first_notice_date
last_delivery_date
expiration_date
```

Not every field applies equally to all instruments, but missing fields must be explicit.

---

## 7. Continuous contracts

Continuous symbols are research constructs, not executable exchange contracts.

They must store:

- source contracts,
- roll dates,
- roll rule,
- price-adjustment rule,
- volume/open-interest criteria,
- version.

A Signal and confirmed Trade always reference an actual contract, not only a continuous symbol.

---

## 8. Verification states

```text
VERIFIED
PROVIDER_DOCUMENTED
USER_CONFIRMED
OUTDATED
CONFLICTED
UNKNOWN
```

If contract economics are `OUTDATED`, `CONFLICTED`, or `UNKNOWN`, the system must block risk/PnL-dependent Signal activation.

---

## 9. Scope rule

SixEyes v3 active market scope is NQ and GC.

Additional instruments require an explicit architecture change and a new verified Registry entry.
