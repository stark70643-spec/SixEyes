# Trade Contract

**Document ID:** `SIXEYES-TRADE-CONTRACT-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Required fields

```text
trade_id
signal_id
signal_version_at_confirmation
account_id
account_type
instrument
contract_id
direction
trade_state
trade_version
confirmation_id
confirmation_time
strategy_id
strategy_version
genome_id
rule_profile_id
rule_profile_version
risk_policy_id
risk_policy_version
position_proposal_id
intended_entry
intended_stop
intended_tp1
intended_tp2
intended_contracts
entered_quantity
exited_quantity
open_quantity
average_entry_price
average_exit_price
realized_gross_pnl
unrealized_gross_pnl
total_costs
realized_net_pnl
estimated_net_liquidation_pnl
currency
pnl_methodology_version
created_at
updated_at
```

## Invariants

- instrument is NQ or GC,
- actual contract is required,
- intended contracts are whole and positive,
- entered/exited/open quantities are consistent,
- open quantity cannot be negative,
- average entry is null before first entry fill,
- closed Trade has open quantity zero,
- nonclosed Trade with entry fills has positive open quantity,
- PnL uses Instrument Registry economics effective for the contract,
- Signal and Trade identities remain linked,
- actual Trade data never overwrites Signal fields.

## Planned versus actual

The Trade stores both:

```text
intended_entry / stop / targets / contracts
actual fills and actual quantities
```

This enables execution-quality comparison.

## Trade ownership

A Trade belongs to exactly one Account and one user scope.

Cross-user access is prohibited.
