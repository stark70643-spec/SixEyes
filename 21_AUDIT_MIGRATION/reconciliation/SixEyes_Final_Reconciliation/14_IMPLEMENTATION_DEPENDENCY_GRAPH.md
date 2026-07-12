# Implementation Dependency Graph

```text
Project Constitution and v3 Freeze
→ Repository / CI / dependency locks
→ Authentication and Credential Vault
→ Database / migrations / audit / event infrastructure
→ Plugin / Provider / Capability / AI Model registries
→ Mock adapters and routers
→ Historical Data Manager
→ Historical Data Creator
→ Data Engine and Feature Store
→ Market State / Context / Memory
→ Accounts and deterministic Risk
→ Signal candidate / QA / lifecycle / expiry
→ Full fired-signal API and terminal
→ TAKE TRADE / actual position / Trade / Fill / PnL
→ News Intelligence / News Risk / World Monitor
→ Options and dealer intelligence
→ Strategy / campaigns / validation / replay
→ Genome Engine and Genome Deck
→ God Engine / Governance / Runtime Control
→ AI agents / journal / knowledge / recommendations
→ Alpha / AIDE / advanced learning
→ Full safety, replay, performance, security certification
```

## Hard dependency rules

- Signal activation depends on required data, News Risk, selected Account, Risk, and God decision.
- Trade creation depends on an ACTIVE + TRADABLE Signal and user confirmation.
- God Engine depends on stable typed contracts and cannot compensate for missing hard safety systems.
- Historical Data Creator begins early so SixEyes builds its archive during development and testing.
