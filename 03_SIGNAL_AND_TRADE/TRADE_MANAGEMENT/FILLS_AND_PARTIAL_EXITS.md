# Entry Fills, Exit Fills, and Partial Exits

**Document ID:** `SIXEYES-TRADE-FILLS-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Fill source

```text
MANUAL
BROKER_READ_ONLY
IMPORT
CORRECTION
```

A source indicates where the record came from. It does not imply automatic execution.

## 2. Fill types

```text
ENTRY
EXIT
```

## 3. Entry fill fields

- fill ID,
- Trade ID,
- quantity,
- actual price,
- actual time,
- source,
- broker/external reference where available,
- commissions,
- exchange fees,
- clearing/platform/other fees,
- requested or reference price,
- slippage,
- notes,
- idempotency key.

## 4. Exit fill fields

Additionally:

- exit reason,
- target label,
- position-management note.

Exit reasons:

```text
TP1
TP2
STOP
MANUAL
TIME
SIGNAL_INVALIDATED
NEWS_RISK
ACCOUNT_RISK
SESSION_END
OTHER
```

The reason describes user intent or recorded outcome. It does not imply the system executed the exit.

## 5. Multiple entry fills

Weighted-average entry after entry fill `n`:

```text
new_average_entry =
    (
        prior_average_entry × prior_open_quantity
        + new_entry_price × new_entry_quantity
    )
    /
    (
        prior_open_quantity + new_entry_quantity
    )
```

Stage 10 does not permit adding an ENTRY fill after any EXIT fill unless the Trade's scale-in policy explicitly permits it.

Default:

```text
scale-in after first exit = BLOCK
```

## 6. Partial exits

For each exit:

```text
exit_quantity ≤ current_open_quantity
```

After exit:

```text
new_open_quantity =
    current_open_quantity − exit_quantity
```

State becomes:

```text
new_open_quantity > 0 → PARTIALLY_CLOSED
new_open_quantity = 0 → CLOSED
```

## 7. No reversal

An exit fill cannot exceed open quantity.

A reversal requires:

1. close current Trade,
2. create a separate opposite-direction Trade.

## 8. Fill validation

- positive whole-contract quantity,
- positive price,
- tick alignment,
- timestamp not before allowed Trade time without correction,
- duplicate external reference handling,
- non-negative costs,
- matching instrument and contract,
- matching Account,
- Trade not terminal.

## 9. Deletion prohibition

Ordinary fills are append-only.

Mistakes are corrected through reversal/superseding correction records.

## 10. Idempotency

Preferred key:

```text
fill:{trade_id}:{source}:{external_reference_or_client_id}
```
