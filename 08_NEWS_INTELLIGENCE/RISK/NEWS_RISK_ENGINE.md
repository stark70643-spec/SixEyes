# News Risk Engine

**Document ID:** `SIXEYES-NEWS-RISK-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Inputs

- event cluster,
- source authority,
- independent confirmations,
- verification and conflict state,
- publication and first-seen times,
- scheduled event metadata,
- NQ/GC relevance,
- expected volatility,
- current session,
- current MIP regime,
- Strategy News policy,
- Account News restrictions,
- Signal lifecycle,
- source health and freshness.

## 2. Risk factors

```text
event severity
market relevance
source confidence
event confidence
surprise or unexpectedness
time proximity
breaking/developing status
conflict uncertainty
liquidity/session sensitivity
Account prohibition
Strategy prohibition
source-health uncertainty
```

## 3. Output

```text
news_risk_id
news_cluster_id
instrument
signal_id
account_id
risk_level
risk_score
scheduled
breaking
risk_window_start
risk_window_end
primary_event_time
event_category
relevance_score
source_confidence
event_confidence
verification_state
expected_volatility
recommended_action
reason_codes
conflicts
warnings
created_at
expires_at
methodology_version
```

## 4. Hard Account and Strategy rules

A Funded Account may prohibit trading around defined events.

A Strategy may require avoidance.

The strictest valid restriction wins.

## 5. Risk actions

Candidate mapping:

```text
NONE      → NORMAL
LOW       → MONITOR
MODERATE  → CAUTION_NEW_ENTRY
HIGH      → REDUCE_NEW_ENTRY_RISK or BLOCK_NEW_ENTRY
CRITICAL  → BLOCK_NEW_ENTRY or EXPIRE_PENDING_SIGNAL
UNKNOWN   → REVIEW_REQUIRED or BLOCK_NEW_ENTRY
```

The exact mapping is versioned by Account and Strategy policy.

## 6. Signal behavior

Before activation:

- hard block prevents ACTIVE + TRADABLE,
- caution remains visible,
- expired News decision blocks activation.

For an active unconsumed Signal:

- start of prohibited risk window may expire the Signal,
- risk update may invalidate only when thesis-specific invalidation policy says so,
- history is preserved.

For a confirmed Trade:

- issue warning,
- update journal/system context,
- do not auto-close.

## 7. Confidence ceiling

Risk confidence cannot exceed the lowest justified bound from:

- source authority,
- cluster confidence,
- market relevance confidence,
- freshness,
- health.

## 8. Conflict

Critical unresolved source conflict may raise risk to UNKNOWN even when severity is unclear.

## 9. No directional shortcut

A high-risk event may increase expected volatility without a reliable direction.

The engine must permit:

```text
directional_bias = UNKNOWN
expected_volatility = HIGH
```
