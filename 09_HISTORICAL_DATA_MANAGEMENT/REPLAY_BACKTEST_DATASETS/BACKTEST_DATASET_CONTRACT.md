# Backtest Dataset Contract

A backtest dataset defines:

- exact market data,
- contract and roll policy,
- options data,
- News data,
- intelligence features,
- Account/Risk rules where applicable,
- Strategy and Genome version,
- sample window,
- warm-up window,
- training/validation/test segmentation,
- quality thresholds,
- leakage controls,
- cost/slippage assumptions,
- replay ordering,
- checksums.

## Separation

```text
Backtest Dataset
≠ Replay Bundle
```

A replay bundle reconstructs historical system knowledge.

A backtest dataset may intentionally include research features and segmentation, but must still prevent future leakage.
