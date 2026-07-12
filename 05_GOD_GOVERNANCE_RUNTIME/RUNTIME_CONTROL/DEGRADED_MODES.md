# Degraded Mode Governance

**Document ID:** `SIXEYES-RUNTIME-DEGRADED-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Principle

A degraded mode is explicitly approved reduced functionality.

It is not silent failure.

## Degraded-mode contract

```text
degraded_mode_id
affected_scope
missing_or_degraded_capability
permitted_operations
blocked_operations
fallback_source_or_method
confidence_ceiling
required_warnings
maximum_duration
entry_conditions
exit_conditions
policy_id
```

## Examples

- primary live feed unavailable, verified fallback feed active,
- higher-order options Greeks unavailable while Strategy declares them optional,
- AI explanation unavailable while deterministic decision remains available,
- World Monitor unavailable while official News sources remain healthy.

## Prohibitions

A degraded mode cannot permit:

- missing critical Account rules,
- missing deterministic Risk,
- unverified instrument economics,
- expired Signal decisions,
- invalid licensing,
- Security failure.

## Visibility

The terminal shows:

- degraded capability,
- fallback,
- confidence impact,
- allowed and blocked actions,
- start time,
- maximum duration.
