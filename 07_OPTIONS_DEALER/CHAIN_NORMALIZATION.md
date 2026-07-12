# Options Chain Normalization

**Document ID:** `SIXEYES-OPT-CHAIN-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Normalize provider-native chain data into a canonical point-in-time chain snapshot.

## 2. Chain snapshot identity

```text
chain_snapshot_id
instrument
underlying_contract_id
underlying_reference_price
underlying_reference_type
valuation_timestamp
provider_id
plugin_id
chain_schema_version
adapter_version
contract_count
expiration_count
strike_count
completeness
quality_state
freshness_state
warnings
```

## 3. Contract-level record

```text
option_contract_id
bid
ask
last
bid_size
ask_size
trade_volume
open_interest
open_interest_as_of
settlement
implied_volatility
delta
gamma
vega
theta
rho
vanna
charm
source classifications
methodology references
field timestamps
quality warnings
```

## 4. Point-in-time rule

All contracts in a snapshot need not share the identical provider timestamp, but SixEyes must store:

- snapshot valuation time,
- field-level provider time where available,
- maximum field age,
- chain skew in timestamps,
- completeness.

## 5. Open interest rule

Open interest is generally not a live trade-by-trade field.

SixEyes stores:

```text
open_interest_value
open_interest_as_of
open_interest_source
open_interest_freshness
```

Volume and open interest must never be treated as interchangeable.

## 6. Quote validation

- bid and ask align to option tick,
- size is non-negative,
- ask below bid is invalid unless classified,
- negative IV or impossible Greek values are rejected,
- crossed or locked markets are labeled,
- stale quotes remain stale.

## 7. Partial chain

A chain may be partial because of:

- strike filtering,
- expiration filtering,
- entitlement limits,
- provider outage,
- rate limit,
- adapter failure.

Partial-chain status must propagate to every exposure and dealer-level calculation.

## 8. Deduplication

Use provider contract identity plus valuation timestamp and source sequence where available.

Never deduplicate solely by strike and expiration without option type and underlying contract.

## 9. Underlying reference

Allowed:

```text
FUTURES_LAST
FUTURES_MID
FUTURES_SETTLEMENT
PROVIDER_REFERENCE
SIXEYES_REFERENCE
```

The selected reference is stored and versioned.
