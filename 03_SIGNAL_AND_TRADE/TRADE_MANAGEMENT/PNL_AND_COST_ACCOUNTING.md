# Trade PnL, Fees, and Slippage Accounting

**Document ID:** `SIXEYES-TRADE-PNL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Point-value authority

```text
gross_money =
    price_distance
    × point_value
    × quantity
```

Point value comes from the versioned Instrument Registry.

## 2. Weighted average entry

For entry fills:

```text
average_entry =
    Σ(entry_price_i × entry_quantity_i)
    /
    Σ(entry_quantity_i)
```

## 3. Weighted average exit

For reporting:

```text
average_exit =
    Σ(exit_price_i × exit_quantity_i)
    /
    Σ(exit_quantity_i)
```

This does not replace leg-level realized PnL.

## 4. Realized gross PnL

Long exit leg `i`:

```text
realized_gross_i =
    (exit_price_i − average_entry_cost_basis_i)
    × point_value
    × exit_quantity_i
```

Short exit leg `i`:

```text
realized_gross_i =
    (average_entry_cost_basis_i − exit_price_i)
    × point_value
    × exit_quantity_i
```

Total:

```text
realized_gross_pnl =
    Σ realized_gross_i
```

## 5. Unrealized gross PnL

Long:

```text
unrealized_gross_pnl =
    (mark_price − average_entry)
    × point_value
    × open_quantity
```

Short:

```text
unrealized_gross_pnl =
    (average_entry − mark_price)
    × point_value
    × open_quantity
```

Mark price source and freshness are stored.

## 6. Costs

```text
fill_cost =
    commission
    + exchange_fees
    + clearing_fees
    + platform_fees
    + other_fees
```

Actual costs remain separate by category.

## 7. Slippage

Entry slippage for LONG:

```text
(entry_fill − reference_entry)
× point_value
× quantity
```

Entry slippage for SHORT:

```text
(reference_entry − entry_fill)
× point_value
× quantity
```

Exit slippage uses an explicit exit reference such as intended target, stop trigger, requested exit, or contemporaneous midpoint.

Adverse slippage is positive cost.

Favorable slippage is stored separately and does not become a negative fee unless the methodology explicitly permits netting.

## 8. Realized net PnL

```text
realized_net_pnl =
    realized_gross_pnl
    − realized_costs
```

Costs associated with still-open quantity must be allocated according to the PnL methodology.

Stage 10 candidate policy:

- entry costs are allocated proportionally as quantity is exited,
- exit costs are realized immediately,
- remaining entry costs stay allocated to open quantity.

## 9. Estimated net liquidation PnL

```text
estimated_net_liquidation_pnl =
    realized_gross_pnl
    + unrealized_gross_pnl
    − all_recorded_costs
    − estimated_future_exit_costs
```

It is an estimate and must be labeled.

## 10. Currency and precision

- base currency: USD,
- money: fixed decimal,
- price: instrument precision,
- reporting rounding occurs only at presentation,
- internal calculations preserve declared precision.

## 11. PnL snapshot

Each snapshot stores:

- Trade version,
- fill set checksum,
- mark price and source,
- point value and Registry version,
- formula version,
- realized and unrealized values,
- costs,
- freshness,
- created time.

## 12. Corrections

A corrected fill creates a new PnL snapshot.

Prior snapshots remain historical.
