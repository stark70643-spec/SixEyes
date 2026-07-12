# News Risk

Levels:

```text
NONE
LOW
MODERATE
HIGH
CRITICAL
UNKNOWN
```

Every fired Signal shows the relevant event, risk level, risk window, NQ and GC relevance, expected volatility, freshness, source confidence, verification state, and recommended action.

A verified critical or prohibited scheduled-event window may block or expire a new-entry Signal.

An existing confirmed Trade receives warnings only. News Intelligence cannot modify or close it automatically.

`UNKNOWN` risk is never treated as `NONE`.
