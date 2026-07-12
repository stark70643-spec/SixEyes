# Market Event Normalization Rules

**Document ID:** `SIXEYES-DATA-NORMALIZE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Symbol normalization

```text
provider symbol
→ provider symbol mapping
→ canonical root
→ canonical contract ID
```

No fuzzy matching is allowed for production market events.

Unknown mappings are quarantined.

## 2. Price normalization

- Preserve provider price.
- Convert only when provider unit is explicitly known.
- Validate against Instrument Registry increment.
- Store canonical decimal precision.
- Record conversion method and adapter version.

## 3. Quantity normalization

Quantity must declare its unit.

Examples:

```text
CONTRACT
TROY_OUNCE
INDEX_NOTIONAL
```

Canonical futures event quantity is stored in contracts unless a domain-specific schema states otherwise.

## 4. Time normalization

Store all available timestamps.

Convert canonical operational timestamps to UTC.

Do not overwrite provider/exchange time with ingestion time.

## 5. Sequence normalization

Provider sequence is preserved.

Canonical sequence may be created within a provider/contract/event-family stream.

Sequence resets are explicit events, not hidden.

## 6. Duplicate detection

Preferred keys:

1. exchange/provider event ID,
2. provider sequence,
3. deterministic fingerprint.

Fingerprints include stable semantic fields and exclude ingestion-only timestamps.

## 7. Trade-side classification

Use this precedence:

1. provider/exchange aggressor flag,
2. exchange condition,
3. approved deterministic inference,
4. UNKNOWN.

Inferred aggressor side is labeled as inferred.

## 8. Warning propagation

A normalization warning remains attached through:

- canonical event,
- feature calculation,
- Market State,
- Signal evidence,
- Historical Dataset,
- replay/backtest result.

Warnings cannot disappear silently.
