# Options Flow Intelligence

**Document ID:** `SIXEYES-OPT-FLOW-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Input fields

- option trade,
- contract identity,
- trade price,
- bid/ask at trade time,
- size,
- exchange condition,
- multi-leg identifier where available,
- underlying reference,
- provider timestamp,
- volume,
- later open-interest update.

## Trade-side classification

```text
AT_ASK
ABOVE_ASK
AT_BID
BELOW_BID
MID
UNKNOWN
```

Classification is not participant identity.

## Flow labels

```text
BLOCK
SWEEP
MULTI_LEG
SINGLE_LEG
OPENING_INFERRED
CLOSING_INFERRED
ROLL_INFERRED
HEDGE_INFERRED
DIRECTIONAL_INFERRED
VOLATILITY_INFERRED
UNKNOWN
```

Every inferred label stores confidence and method.

## Premium

```text
premium =
    option_trade_price
    × option_contract_multiplier
    × quantity
```

Fees are not included unless provided.

## Opening/closing inference

Possible evidence:

- next OI update,
- trade volume,
- prior OI,
- exchange flags,
- multi-leg context,
- provider analytics.

Until confirmed, opening/closing remains inferred.

## Flow aggregation

Aggregate by:

- strike,
- expiration,
- option type,
- trade side,
- premium,
- time window,
- moneyness,
- 0DTE state.

## Signal use

Flow contributes evidence and conflict.

A single large trade cannot independently authorize a Signal.
