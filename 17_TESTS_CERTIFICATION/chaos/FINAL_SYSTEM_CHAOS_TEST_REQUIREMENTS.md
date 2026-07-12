# Final System Chaos Test Requirements

Inject:

- market provider outage,
- News conflict,
- options provider staleness,
- event-bus partition,
- Risk timeout,
- Vault outage,
- database failover,
- object-storage corruption,
- model rate limit,
- bad deployment,
- global kill switch,
- partial disaster recovery.

Prove fail-closed behavior, no forbidden Signal activation, no Trade modification, no secret exposure, complete audit, explicit data gaps, and verified recovery before re-enabling production.
