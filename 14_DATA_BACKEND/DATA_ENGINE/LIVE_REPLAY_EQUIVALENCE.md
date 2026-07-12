# Live and Replay Equivalence

**Document ID:** `SIXEYES-DATA-EQUIV-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Constitutional rule

Live and replay must use the same:

- Instrument Registry,
- symbol/contract resolver,
- normalizer,
- validation rules,
- Session Calendar,
- Feature Registry,
- formula implementations,
- Market State logic,
- Signal lifecycle logic,
- Account/risk rules.

## Allowed differences

- event transport,
- clock source,
- playback speed,
- external provider connection,
- AI fixture policy,
- user-action fixture.

## Replay clock

Replay provides a virtual clock implementing the same Clock interface used by live logic.

Domain logic must not call the operating-system clock directly.

## Equivalence comparison

For the same canonical input sequence:

```text
live_output_hash == replay_output_hash
```

for deterministic artifacts, after excluding explicitly non-semantic operational fields such as processing latency.

Compare:

- canonical events,
- feature values,
- Market State,
- Signal status transitions,
- expiry,
- Risk decisions,
- Account decisions,
- God decisions where deterministic,
- audit-semantic fields.

## External AI

External AI output is not assumed deterministic.

Use:

- recorded response,
- fixed test fixture,
- local deterministic substitute,
- or disabled AI path.

## Failure criteria

Equivalence fails when:

- feature values differ beyond declared tolerance,
- Signal status differs,
- expiry time/reason differs,
- Account/Risk decision differs,
- future data leaks into replay,
- calendar version differs without declaration,
- formula version differs without declaration.
