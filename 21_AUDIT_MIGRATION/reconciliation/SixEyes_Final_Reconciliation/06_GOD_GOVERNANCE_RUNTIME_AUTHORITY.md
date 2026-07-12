# God Engine, Governance, and Runtime Authority

| Component | Owns | Cannot do |
|---|---|---|
| God Engine | Evidence synthesis, engine trust, final Signal activation governance, research evolution proposals | Override hard risk/account/security/license blocks; create or modify Trades |
| Governance Controller | Policy resolution, approval, versioned change records, fail-closed decisions | Execute broker actions or expose secrets |
| Runtime Control | Apply scoped DEGRADED/PAUSED/BLOCKED/HALTED/QUARANTINED/FROZEN states and recovery | Close or alter open Trades |
| Risk Engine | Deterministic risk and account safety | Be overridden by AI or God Engine |
| Human user | TAKE TRADE, actual position confirmation, approve/edit/ignore suggestions | Bypass immutable audit or reuse an EXPIRED signal as tradable |

## Evolution rule

God Engine may evolve engines inside isolated research campaigns.

Production promotion requires:

```text
Evidence
→ Validation
→ Benchmark
→ User approval
→ Versioned deployment
→ Monitoring
→ Rollback capability
```
