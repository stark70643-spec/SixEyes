# Master Acceptance Matrix

Critical tests include:

- Non-ACTIVE Signals never show TAKE TRADE
- EXPIRED Signals are immediately non-tradable
- Full fired-Signal fields are mandatory
- Duplicate Trade creation is blocked
- Actual R:R below 1:1 is blocked
- Account and News Risk blocks cannot be overridden
- Trade changes require user approval
- Credentials never leak
- Provider failure causes correct degraded/fallback state
- Historical data preserves provenance
- Replay reproduces deterministic logic
- God Engine cannot create broker payloads
- Runtime states cannot auto-close Trades
