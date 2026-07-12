# Official Source Connector Architecture

**Document ID:** `SIXEYES-NEWS-OFFICIAL-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Connector families

- exchange notices and market-status communications,
- central-bank calendars, statements, minutes, speeches, and emergency notices,
- government economic releases,
- treasury and fiscal releases,
- regulator notices,
- energy and commodity reports,
- official emergency and infrastructure notices.

## Connector requirements

Every connector must:

- identify the exact publisher,
- preserve canonical URL or source identifier,
- preserve publication and update times,
- capture correction/retraction state,
- respect terms and rate limits,
- expose capability health,
- normalize timezone,
- identify scheduled versus unscheduled publication,
- preserve raw metadata allowed by rights,
- emit idempotent source-item IDs.

## Scheduled releases

Official release calendars are preferred for:

- event identity,
- scheduled time,
- release status,
- revision state.

A third-party economic calendar may supplement but not silently replace the official schedule when the official source is available.

## Emergency notices

Unscheduled official notices receive:

- immediate ingestion priority,
- short freshness window,
- high verification authority,
- explicit market relevance assessment.

## Connector failure

Failure of one official connector does not convert risk to NONE.

It creates:

```text
source_health = FAILED
news_risk_visibility = DEGRADED or UNKNOWN
```
