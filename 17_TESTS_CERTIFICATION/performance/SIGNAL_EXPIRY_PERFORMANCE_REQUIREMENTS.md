# Signal Expiry and Live Queue Performance Requirements

The production implementation must benchmark:

- 100 active Signals,
- 1,000 historical Signals,
- simultaneous session cutoff,
- rapid price-based expiry events,
- provider-health degradation,
- News-window activation,
- concurrent TAKE TRADE and expiry attempts,
- WebSocket queue updates.

Design constraints:

- expiry evaluation is idempotent,
- lifecycle transitions use optimistic or transactional concurrency control,
- stale timers cannot overwrite newer state,
- only semantic updates are broadcast,
- tradable queue removal is immediate after committed expiry,
- no polling frequency is claimed until benchmarked.
