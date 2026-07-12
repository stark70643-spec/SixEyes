# Signal News Intelligence Payload

**Document ID:** `SIXEYES-NEWS-SIGNAL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
Every fired Signal includes:

```text
news_risk_id
risk_level
risk_score
recommended_action
primary_event
event_category
scheduled_or_breaking
scheduled_time
first_seen_time
risk_window_start
risk_window_end
time_to_event
NQ_relevance
GC_relevance
directional_bias
directional_confidence
expected_volatility
verification_state
source_confidence
event_confidence
independent_source_count
primary_source_references
freshness_state
conflicts
warnings
summary
```

## Display rules

- show UNKNOWN distinctly,
- show countdown for scheduled events,
- show breaking/developing badge,
- show verification state,
- show source count and primary-source state,
- show exact action impact,
- show last update,
- show World Monitor or other aggregator as source chain, not original authority.

## Action examples

```text
NORMAL
CAUTION — EVENT IN 12 MIN
BLOCK NEW ENTRY
SIGNAL EXPIRED — NEWS WINDOW STARTED
TRADE WARNING ONLY
REVIEW REQUIRED — CONFLICTED SOURCES
```

## Full analysis

Full analysis shows:

- event timeline,
- source lineage,
- corrections,
- NQ/GC relevance channels,
- historical analogies,
- market reaction,
- policy rule that caused the action.

## No hidden risk

A missing News provider or failed capability is visible in the Signal health section.
