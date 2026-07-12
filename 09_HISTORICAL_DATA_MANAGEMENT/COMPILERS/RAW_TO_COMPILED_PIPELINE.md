# Raw-to-Compiled Pipeline

```text
Raw Partition
→ Normalizer
→ Canonical Partition
→ Structural Validator
→ Quality Engine
→ Gap Scanner
→ Optional Repair
→ Bar / Session / Feature Compiler
→ Dataset Checksum
→ Catalog Registration
→ Replay/Backtest Readiness
```

## Hard rule

No compiled dataset is marked READY when a critical quality failure exists.

## Warning propagation

Warnings are copied into:

- dataset catalog,
- replay bundle,
- backtest manifest,
- research results,
- Signal research records.

Warnings cannot disappear silently between stages.
