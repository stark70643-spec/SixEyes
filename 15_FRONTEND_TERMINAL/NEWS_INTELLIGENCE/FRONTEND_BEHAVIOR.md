# News Intelligence Frontend Behavior

**Document ID:** `SIXEYES-UI-NEWS-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Theme

- dark-purple foundation,
- lime-green highlights,
- large bold typography,
- high contrast,
- original SixEyes identity.

## Views

- News Intelligence Deck,
- scheduled calendar,
- breaking feed,
- event detail,
- source lineage,
- NQ relevance,
- GC relevance,
- source/plugin health,
- historical replay.

## Event card

Show:

- headline,
- category,
- scheduled or breaking,
- risk level,
- NQ relevance,
- GC relevance,
- verification,
- source confidence,
- independent source count,
- expected volatility,
- countdown or first-seen time,
- recommended action,
- conflicts and warnings.

## Source lineage

The user can see:

```text
original source
→ publisher/newswire
→ aggregator or World Monitor
→ SixEyes normalized event
```

## Signal relationship

Show impacted Signals:

- blocked,
- expired,
- caution,
- Trade warning only.

## Health

World Monitor and every other plugin have independent capability health.

A global green plugin status cannot hide a failed critical capability.

## Accessibility

- keyboard navigation,
- no color-only risk meaning,
- text risk labels,
- screen-reader event summaries,
- reduced motion,
- large targets,
- timezone shown explicitly.
