# SixEyes Deployment Architecture

**Document ID:** `SIXEYES-DEPLOYMENT-ARCH-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Environments

```text
LOCAL
DEVELOPMENT
TEST
RESEARCH
STAGING
PRODUCTION
REPLAY
```

Production credentials, data, and routes are isolated.

## Deployment units

Candidate units:

- terminal web application,
- backend gateway/API,
- identity and access,
- credential vault adapter,
- market ingestion workers,
- options ingestion/analytics,
- News ingestion/intelligence,
- MIP services,
- Signal service,
- Account/Risk service,
- Trade Management,
- God/Governance/Runtime Control,
- Historical Manager/Creator workers,
- Research orchestration workers,
- event bus,
- transactional databases,
- time-series/analytics store,
- object storage,
- cache,
- observability stack.

## Logical production topology

```text
Public Edge
→ WAF / TLS / Authentication
→ Terminal Backend Gateway
→ Internal Domain APIs and Event Bus
→ Databases / Object Storage / Cache
→ External Provider Adapters
```

External adapters are isolated from core domain write stores.

## Data placement

- transactional state in ACID database,
- append-only domain/audit events in event store or durable log,
- large historical partitions in object storage,
- analytical projections in query-optimized stores,
- secrets in managed vault,
- cache treated as disposable.

## Scaling

Scale independently by capability and workload.

High-volume ingestion, historical compilation, research, and terminal read models must not compete for the same critical resources without quotas.

## Non-execution boundary

No deployment unit contains an order-routing capability in SixEyes v3.
