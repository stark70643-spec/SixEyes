# Scheduled Event Risk Windows

**Document ID:** `SIXEYES-NEWS-SCHEDULED-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Scheduled event record

```text
scheduled_event_id
official_event_id
name
category
scheduled_time
timezone
time_precision
source_id
release_status
revision_status
expected_impact
instrument_relevance
window_policy_id
```

## 2. Window policy

A policy defines:

```text
pre_event_duration
post_event_duration
post_release_stabilization_condition
applicable instruments
applicable Strategies
applicable Accounts
risk level
recommended action
```

Durations are not hard-coded globally.

## 3. Window states

```text
OUTSIDE_WINDOW
PRE_EVENT
EVENT_DUE
RELEASED_UNVERIFIED
POST_EVENT_UNSTABLE
POST_EVENT_STABILIZING
WINDOW_CLOSED
DELAYED
CANCELLED
UNKNOWN
```

## 4. Delayed release

If an expected release is delayed:

- event does not automatically become safe,
- window may remain active,
- status becomes DELAYED,
- risk may become UNKNOWN.

## 5. Revision

Revised data is a linked event update.

The initial release and revision remain distinguishable.

## 6. Timezone and calendar

Use exact official timezone and calendar.

Daylight-saving handling is versioned.

## 7. Signal expiry

When a prohibited pre-event window starts, a still-unconsumed active Signal may transition:

```text
ACTIVE + TRADABLE
→ EXPIRED + NOT_TRADABLE
reason = NEWS_WINDOW_STARTED
```

This does not close a confirmed Trade.
