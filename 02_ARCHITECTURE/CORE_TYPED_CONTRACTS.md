# Core Typed Contracts

**Document ID:** `SIXEYES-CONTRACTS-CORE-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Rules

- Core semantics use explicit typed fields.
- `dict[str, Any]` is not allowed for primary domain meaning.
- Extension metadata must be bounded and non-authoritative.
- All timestamps use timezone-aware ISO-8601.
- All monetary values include currency.
- All prices include instrument and contract context.
- Every decision stores version, evidence, and source quality.
- Every contract has JSON Schema and Python/TypeScript representations.

## Contract families

- SignalCandidate
- FiredSignal
- SignalStatus
- AccountContext
- FundedRuleProfile
- BrokerAccountContext
- PositionProposal
- Trade
- Fill
- PnL
- NewsRisk
- ProviderHealth
- PluginStatus
- AIModelStatus
- HistoricalDataset
- DataQualityState
- GodDecision
- GovernanceDecision
- RuntimeControlState
