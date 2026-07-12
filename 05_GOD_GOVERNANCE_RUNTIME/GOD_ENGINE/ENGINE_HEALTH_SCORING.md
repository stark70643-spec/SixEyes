# Engine and Capability Health Scoring

**Document ID:** `SIXEYES-GOD-HEALTH-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Health dimensions

```text
availability
freshness
correctness
latency
stability
error_rate_health
drift_health
security_health
licensing_health
capacity_health
dependency_health
```

All dimensions normalize to `[0, 1]`.

## 2. Scope

A health snapshot may describe:

- domain,
- engine,
- capability,
- provider,
- plugin,
- model,
- dataset,
- market,
- Account dependency.

## 3. Candidate score

```text
weighted_health =
    weighted_average(health_dimensions)

critical_ceiling =
    minimum(
        correctness,
        security_health,
        licensing_health,
        dependency_health
    )

health_score =
    minimum(
        weighted_health,
        critical_ceiling
    )
    × 100
```

Security or licensing hard failure directly blocks applicable production use.

## 4. Health states

```text
HEALTHY
DEGRADED
PAUSED
BLOCKED
HALTED
QUARANTINED
FROZEN
UNKNOWN
```

Candidate numeric mapping applies only when no hard state exists:

```text
85–100  HEALTHY
65–84   DEGRADED
40–64   PAUSED
0–39    BLOCKED
```

## 5. Capability health

A provider may be healthy overall while one capability is degraded.

Consumers evaluate capability-specific health.

## 6. Staleness

A stale health snapshot cannot authorize production use.

## 7. Recovery hysteresis

Recovery requires a configured number of healthy observations or checks.

A single healthy ping cannot automatically clear a serious failure.

## 8. Manual and automatic state

Every health state stores:

- observed automatic state,
- effective runtime state,
- active directives,
- acknowledgement,
- recovery requirements.

## 9. God Score relationship

Health constrains the God Score.

It does not independently approve a Signal.
