# SixEyes Legacy Audit — TDS-002 Chapter 1 Summary

## Source

`Technical Design specification/TDS-002/TDS-002_CH01_Market_Intelligence_Philosophy.md`

- Document ID: `TDS-002-CH01`
- Legacy status: `Revised Freeze Candidate`
- Version: `1.1.0`
- Size: **476 lines / 1354 words**

## Disposition

```text
MERGE AS MIP PHILOSOPHY BASELINE
+
SUPERSEDE SIGNAL, ACCOUNT, NEWS, HISTORICAL, PROVIDER, AND AUTHORITY DETAILS
```

## Strong concepts to preserve

- NQ and GC as the primary markets.
- MIP as a multi-stage intelligence platform rather than a single engine.
- Truth before speed, deterministic intelligence, explainable transformations, certification, versioning, and governance.
- Provider-independent acquisition and canonical objects.
- Market State → Context → Memory → DNA → Knowledge Graph → Institutional Intelligence.
- Signal Generation, Signal Status, Risk Management, and God Engine oversight.
- Explicit signal freshness, expiry, invalidation, blocking, and risk rejection.
- Reward-to-risk policies centered on 1:1 and 1:2.
- God Engine as a cross-cutting supervisory and evolutionary engine subordinate to governance.

## Required supersessions

1. **Signal status**
   - A generated signal is not yet fired.
   - A signal is fired only when it is `ACTIVE + TRADABLE`.
   - Only active and tradable signals may display `TAKE TRADE`.
   - Expiry must transition the signal to `EXPIRED + NOT_TRADABLE`.

2. **Full fired-signal content**
   - Identity, strategy, Genome, campaign, tier
   - Entry zone/current price/maximum chase
   - Stop/invalidation/placement reason
   - TP1 at 1:1 and TP2 at 1:2
   - Selected account and rule profile
   - Contract sizing and account buffers
   - News Risk and risk window
   - Market, options, liquidity, volatility, and session evidence
   - God Engine scores, conflict, and negative evidence
   - Provider/data health
   - Expiry conditions and countdown
   - User actions

3. **Signal versus Trade**
   - `SIGNAL GENERATED ≠ ACTIVE SIGNAL ≠ TRADE TAKEN`.
   - Trade exists only after account selection, actual position details, validation, and user confirmation.
   - No execution interface may place orders automatically.

4. **Accounts**
   - Add Funded Accounts and Broker Accounts.
   - Final signal actionability is account-specific.
   - Add funded-rule versioning, user edits, rule-change detection, and Free-Tier Funded Account Rules AI.

5. **News**
   - Add World Monitor as one plugin inside a multi-source News Intelligence system.
   - Every fired signal includes News Risk.
   - Critical risk windows may block or expire a signal.

6. **Historical data**
   - Replace the single `Historical Repository` concept with:
     - Historical Data Manager
     - Historical Data Creator
   - Preserve provider history, SixEyes live-captured history, and SixEyes-derived history separately.

7. **Provider and AI infrastructure**
   - Add Plugin Registry, Provider Capability Registry, Data Router, Credential Vault, AI Provider Registry, AI Model Registry, and AI Model Router.
   - Add cost, subscription, entitlement, license, health, and procurement management.

8. **Canonical objects**
   Add explicit objects or contracts for:
   - NewsRisk
   - AccountContext
   - FundedRuleProfile
   - BrokerAccountContext
   - Trade
   - Fill
   - PnL
   - HistoricalDataset
   - DataQualityState
   - ProviderHealth
   - PluginStatus
   - AIModelStatus
   - GodDecision

9. **God Engine authority**
   - God Engine may recommend and supervise evolution.
   - It may not silently alter frozen architecture, risk rules, providers, models, funded rules, credentials, or live trades.
   - Changes require evidence, tests, approval, monitoring, and rollback.

10. **Performance targets**
    - Legacy timing values are benchmark hypotheses, not certified requirements.
    - Signal firing must wait for all mandatory account, news, risk, data-health, and God Engine validations.

## Theme authority

TDS-002 Chapter 1 does not override the current terminal design.

The canonical theme remains:

```text
Dark purple
Lime green
Original SixEyes identity
Large bold readable typography
```

No cyan/blue legacy theme is restored.
