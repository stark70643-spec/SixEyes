# SLO and Incident Model

## Service indicators

- availability,
- freshness,
- correctness,
- latency,
- completeness,
- durability,
- recovery time,
- cost efficiency.

## Incident severity

```text
SEV-0  security, integrity, or forbidden activation emergency
SEV-1  critical production capability unavailable or corrupt
SEV-2  major degraded functionality
SEV-3  limited operational issue
SEV-4  minor defect or research-only impact
```

## Incident workflow

```text
Detect
→ activate scoped control
→ preserve evidence
→ assign incident commander
→ mitigate
→ verify recovery
→ release controls
→ retrospective
→ Failure Memory / policy update
```

Open Trades are not automatically modified by incident controls.
