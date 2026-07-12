# Trade, Fill, and PnL

**Status:** `IMPLEMENTATION SPEC REQUIRED`

PnL uses actual fills.

```text
Long gross PnL  = (Exit − Entry) × Point Value × Quantity
Short gross PnL = (Entry − Exit) × Point Value × Quantity

Net PnL = Gross PnL − Commissions − Exchange Fees − Slippage Costs
```

Partial exits are calculated per fill leg and summed.

Tick size, multiplier, and point value must come from the Instrument Registry.
