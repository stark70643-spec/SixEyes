# Session and Exchange Calendar Architecture

**Document ID:** `SIXEYES-DATA-CALENDAR-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Purpose

The Session Calendar assigns exchange trading dates, session identities, holidays, maintenance breaks, early closes, event windows, and research sub-sessions.

## Authority

Exchange trading hours and holidays are dynamic configuration sourced from verified exchange or provider references.

They are not permanently hard-coded in strategy logic.

## Calendar hierarchy

```text
Exchange Calendar
→ Product Calendar
→ Contract Calendar
→ Trading Date
→ Session
→ Research Sub-session
```

## Session families

Canonical research labels may include:

```text
OVERNIGHT
ASIA
LONDON
PRE_NEW_YORK
NEW_YORK_OPEN
NEW_YORK_MORNING
MIDDAY
NEW_YORK_AFTERNOON
SETTLEMENT_WINDOW
MAINTENANCE_BREAK
CLOSED
UNKNOWN
```

These labels are analytical overlays.

They do not replace exchange trading-session truth.

## Calendar fields

```text
calendar_id
exchange
product
timezone
calendar_version
effective_from
effective_to
regular_sessions
holiday_overrides
early_close_overrides
maintenance_windows
settlement_windows
source_reference
verified_at
```

## Trading date

The exchange trading date may differ from the UTC or local calendar date.

Every market event stores both:

- UTC event timestamp,
- exchange trading date.

## Unknown calendar state

If calendar information is unavailable or conflicted:

- raw capture continues,
- event session becomes `UNKNOWN`,
- session-dependent features are unavailable,
- session-dependent Signals cannot become ACTIVE + TRADABLE.

## Versioning

A replay uses the calendar version effective at the replayed time.

Current calendar updates must not rewrite historical session assignments silently.
