# Options Historical Data and Replay

**Document ID:** `SIXEYES-OPT-REPLAY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Historical capture

Capture where rights permit:

- option contract definitions,
- chain snapshots,
- quotes,
- trades,
- volume,
- OI snapshots,
- IV and Greeks,
- volatility surfaces,
- provider GEX,
- dealer levels,
- methodology versions,
- underlying reference,
- provider health,
- quality and freshness.

## Source separation

```text
Provider raw options history
SixEyes live-captured options history
Provider-derived options analytics
SixEyes-derived options analytics
```

These remain separate.

## Replay bundle

An options replay bundle stores:

```text
dataset_ids
contract_registry_version
chain_schema_version
adapter_version
methodology_versions
rate-source version
calendar version
underlying dataset IDs
OI as-of timestamps
provider-health fixtures
quality warnings
checksums
```

## No current-model rewriting

Historical provider Greeks remain as originally recorded.

If SixEyes recalculates with a new model, it creates a new derived dataset.

## Time consistency

Replay must ensure:

- option data is not visible before its historical timestamp,
- OI uses the historical as-of date,
- underlying reference uses historical time,
- expiration clocks use historical calendar versions,
- provider levels use historical methodology versions.

## 0DTE replay

0DTE replay requires high-resolution timestamps.

Daily-only chains are insufficient for intraday hedging-pressure claims.

## AI and provider analytics

Historical AI/provider narratives are stored or fixture-based.

Current model output cannot be injected into historical time without explicit retrospective labeling.
