# Core Formula Reference

**Document ID:** `SIXEYES-FORMULA-CORE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
---

## F-001 Tick Count

```text
ticks = price_distance / tick_size
```

Requirements:

- `tick_size > 0`
- result must be integral within configured tolerance for exchange-aligned values
- otherwise mark price misalignment

---

## F-002 Money Value of Price Movement

```text
money_per_contract = price_distance × point_value
```

Equivalent:

```text
money_per_contract = tick_count × tick_value
```

Property:

```text
tick_size × point_value = tick_value
```

---

## F-003 Long Gross PnL

```text
gross_pnl = (exit_price − entry_price) × point_value × quantity
```

---

## F-004 Short Gross PnL

```text
gross_pnl = (entry_price − exit_price) × point_value × quantity
```

---

## F-005 Net PnL

```text
net_pnl =
    gross_pnl
    − commissions
    − exchange_fees
    − slippage_cost
```

---

## F-006 Partial-Exit PnL

For exit leg `i`:

```text
leg_pnl_long_i =
    (exit_price_i − entry_price) × point_value × exit_quantity_i

leg_pnl_short_i =
    (entry_price − exit_price_i) × point_value × exit_quantity_i
```

Total:

```text
gross_pnl = Σ leg_pnl_i
```

Validation:

```text
Σ exit_quantity_i ≤ entered_quantity
```

---

## F-007 Risk per Contract

Long:

```text
risk_per_contract =
    (entry_price − stop_price) × point_value
```

Short:

```text
risk_per_contract =
    (stop_price − entry_price) × point_value
```

Risk must be positive.

---

## F-008 Reward-to-Risk

Long:

```text
reward = target_price − entry_price
risk   = entry_price − stop_price
R:R    = reward / risk
```

Short:

```text
reward = entry_price − target_price
risk   = stop_price − entry_price
R:R    = reward / risk
```

SixEyes accepts only target structures representing 1:1 and 1:2 within configured tick tolerance.

Actual `R:R < 1.0` is blocked.

---

## F-009 Bar Construction

For events in interval `[t0, t1)`:

```text
open  = first valid trade price
high  = maximum valid trade price
low   = minimum valid trade price
close = last valid trade price
volume = Σ trade_quantity
trade_count = number of valid trade events
```

An empty interval produces no trade bar unless an explicit synthetic-empty-bar policy exists. Synthetic empty bars must be labeled.

---

## F-010 Typical Price

```text
typical_price = (high + low + close) / 3
```

---

## F-011 Session VWAP

For trade `i`:

```text
VWAP = Σ(price_i × quantity_i) / Σ(quantity_i)
```

Requirements:

- positive total quantity,
- session/calendar version,
- trade-only or approved event source,
- no silent forward fill across session boundaries.

---

## F-012 Simple Return

```text
simple_return_t = (price_t / price_{t-1}) − 1
```

---

## F-013 Log Return

```text
log_return_t = ln(price_t / price_{t-1})
```

Prices must be positive.

---

## F-014 True Range

```text
TR_t = max(
    high_t − low_t,
    |high_t − close_{t-1}|,
    |low_t − close_{t-1}|
)
```

---

## F-015 Average True Range

Wilder initialization:

```text
ATR_n_initial = mean(TR_1 ... TR_n)
```

Recursive:

```text
ATR_t =
    ((n − 1) × ATR_{t-1} + TR_t) / n
```

Formula version must state whether Wilder, simple, or exponential smoothing is used.

---

## F-016 Realized Volatility

For log returns `r_i` in a window:

```text
variance = Σ(r_i − mean(r))² / denominator
realized_volatility = sqrt(variance)
```

The denominator and any annualization factor must be explicit.

No universal annualization factor is assumed across timeframes.

---

## F-017 Trade Delta

For classified trades:

```text
trade_delta =
    aggressive_buy_quantity
    − aggressive_sell_quantity
```

Unknown-side quantity remains separate and is not forced into buy or sell.

---

## F-018 Quote Midpoint

```text
midpoint = (best_bid + best_ask) / 2
```

Requires valid bid and ask.

---

## F-019 Bid-Ask Spread

```text
spread_points = best_ask − best_bid
spread_ticks  = spread_points / tick_size
```

Negative spread is invalid unless explicitly classified as a crossed-market condition.

---

## F-020 Top-of-Book Imbalance

```text
imbalance =
    (bid_size − ask_size)
    / (bid_size + ask_size)
```

If denominator is zero, result is UNKNOWN.

Expected range:

```text
[-1, 1]
```

---

## Formula test vectors

### NQ one tick

```text
tick_size = 0.25
point_value = 20
tick_value = 5

0.25 × 20 = 5
```

### NQ ten-point movement, one contract

```text
10 × 20 = $200
```

### GC one tick

```text
tick_size = 0.10
point_value = 100
tick_value = 10

0.10 × 100 = 10
```

### GC five-dollar movement, one contract

```text
5 × 100 = $500
```
