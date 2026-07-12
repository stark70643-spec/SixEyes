# SixEyes — Master Architecture Index

**Document ID:** SIXEYES-MAI-001
**Status:** `FROZEN — RC1`
**Scope:** Current frozen architecture plus recovered legacy architecture references

---

## 1. Authority and Purpose

This document is the central navigation and dependency map for SixEyes.

It does not replace detailed specifications. It defines where every major subsystem, engine, workflow, interface, UI module, and data domain belongs.

### Authority order

```text
1. Current explicit architecture freezes
2. Master Architecture Index
3. Current subsystem specifications
4. Implementation specifications
5. Legacy volumes and SAB documents
6. Research suggestions and unapproved ideas
7. Archive copies
```

Where documents conflict, the higher authority wins until a formal audit resolves the conflict.

---

## 2. Permanent Project Scope

- Personal-use AI quantitative research and signal terminal.
- Primary tradable markets: NQ and GC only.
- No automatic order execution.
- Human chooses whether to take a signal.
- Signals and actual trades are separate records.
- Every actionable signal is account-aware, news-aware, risk-validated, explainable, and auditable.
- Target workflow favors 2–3 high-quality confirmed trades per day, not signal volume.

### Core motto

```text
Observe Everything. Explain Everything. Learn Forever.
```

---

## 3. Canonical Top-Level Subsystems

```text
SixEyes
├── Master Governance
├── Core Concept and Six Intelligence Eyes
├── God Engine and Decision Intelligence
├── Market Intelligence Platform (MIP)
├── Market, Liquidity, Volatility, Session, and Macro Intelligence
├── Options and Dealer Intelligence
├── Strategy, Campaign, Genome, and Validation
├── Alpha, Edge, Memory, and Learning
├── Signal and Trade System
├── Risk and Account Management
├── Historical Data Management
│   ├── Historical Data Manager
│   └── Historical Data Creator
├── News Intelligence
├── Plugin and Data Provider System
├── AI Model System
├── Infrastructure and Provider Management
├── Frontend Terminal
├── Backend, API, Event Bus, and Persistence
├── Testing, Audit, Security, and Deployment
└── Legacy Archive and Migration
```

---

## 4. The Six Intelligence Eyes

| Eye | Domain | Core responsibility |
|---|---|---|
| 1 | Price Intelligence | Trend, momentum, volatility, structure, and price action |
| 2 | Liquidity Intelligence | VWAP, profiles, liquidity pools, sweeps, order flow, and auction behavior |
| 3 | Options Intelligence | GEX, Greeks, IV surface, OI, dealer positioning, walls, and 0DTE context |
| 4 | Macro and News Intelligence | Economic events, rates, DXY/VIX context, geopolitics, and news risk |
| 5 | Research Intelligence | Campaigns, genomes, validation, replay, journal, memory, and knowledge |
| 6 | Decision Intelligence | Confluence, conflict, negative evidence, account/risk context, and final explanation |

---

## 5. Canonical Engine and Module Registry

### 5.1 Meta-Intelligence and Orchestration

| ID | Component | Canonical responsibility |
|---|---|---|
| ENG-001 | God Engine | Final meta-controller; supervises, audits, coordinates, reweights, and evolves other engines. |
| ENG-002 | Decision Intelligence Engine | Combines validated evidence into final decision-ready context. |
| ENG-003 | Explainable Decision Engine | Produces evidence-based explanations, invalidation, uncertainty, and audit details. |
| ENG-004 | Confluence Engine | Measures agreement across independent intelligence layers. |
| ENG-005 | Bias Conflict Engine | Detects contradictory engine outputs and reduces false confidence. |
| ENG-006 | Confidence Engine | Produces raw confidence from evidence and penalties. |
| ENG-007 | Confidence Calibration Engine | Calibrates confidence against observed outcomes. |
| ENG-008 | Negative Evidence Engine | Actively searches for reasons to reject or downgrade a setup. |
| ENG-009 | No-Trade Intelligence Engine | Identifies environments where avoiding a trade is the best decision. |

### 5.2 Market Intelligence

| ID | Component | Canonical responsibility |
|---|---|---|
| ENG-010 | Market Intelligence Platform (MIP) | Central market-intelligence environment and coordination layer. |
| ENG-011 | Market DNA Engine | Creates behavioral fingerprints and compares current market behavior with history. |
| ENG-012 | Market Memory Engine | Stores and retrieves historical market, signal, strategy, and failure analogues. |
| ENG-013 | Market Knowledge Graph | Links conditions, strategies, genomes, outcomes, options, liquidity, and research. |
| ENG-014 | Market Structure Engine | Analyzes swings, breaks, trend structure, and structural transitions. |
| ENG-015 | Market Regime Engine | Classifies current market conditions and regime confidence. |
| ENG-016 | Market Evolution Engine | Detects structural changes in how the market behaves over time. |
| ENG-017 | Liquidity Engine | Detects liquidity pools, sweeps, reclaims, and auction behavior. |
| ENG-018 | Volume & Order Flow Engine | Analyzes volume, delta, trades, and participation. |
| ENG-019 | Volatility Intelligence Engine | Analyzes volatility level, compression, expansion, and shock state. |
| ENG-020 | Trap Detection Engine | Detects bull traps, bear traps, failed breakouts, and liquidity traps. |
| ENG-021 | Market Manipulation Pattern Engine | Researches suspicious or deceptive market-behavior patterns. |
| ENG-022 | Session Intelligence Engine | Models behavior by overnight, London, NY open, midday, and close. |
| ENG-023 | Kill Zone Engine | Evaluates high-opportunity and high-risk time windows. |
| ENG-024 | Macro Event Engine | Processes scheduled macro events and event-risk windows. |
| ENG-025 | News Intelligence Engine | Converts global news into structured NQ/GC relevance and News Risk. |
| ENG-026 | News Classification Engine | Classifies news by topic, market, urgency, and source credibility. |
| ENG-027 | News Correlation Engine | Links news to market regime, signals, trades, strategies, and outcomes. |
| ENG-028 | Market Impact Engine | Scores expected NQ/GC impact, volatility, duration, and risk window. |

### 5.3 Options and Dealer Intelligence

| ID | Component | Canonical responsibility |
|---|---|---|
| ENG-029 | Options Intelligence Engine | Coordinates options-chain, dealer, volatility, and exposure intelligence. |
| ENG-030 | Option Chain Engine | Normalizes and analyzes options-chain data. |
| ENG-031 | Greeks Engine | Computes or imports delta, gamma, vega, theta, vanna, and charm. |
| ENG-032 | GEX Engine | Analyzes gamma exposure and gamma-state levels. |
| ENG-033 | Vanna Engine | Analyzes vanna exposure and volatility-price interaction. |
| ENG-034 | Charm Engine | Analyzes time-decay-related delta pressure. |
| ENG-035 | Dealer Position Engine | Estimates or imports dealer-positioning context. |
| ENG-036 | IV Surface Engine | Builds and analyzes implied-volatility surfaces and skew. |
| ENG-037 | Options Regime Engine | Classifies options/dealer regimes and strategy compatibility. |

### 5.4 Institutional Intelligence

| ID | Component | Canonical responsibility |
|---|---|---|
| ENG-038 | Institutional Intelligence Layer | Institutional interpretation of liquidity, dealer, macro, and participation. |
| ENG-039 | Institutional Regime Engine | Creates multidimensional institutional market regimes. |
| ENG-040 | Institutional Risk Engine | Evaluates portfolio heat, tail risk, shock, concentration, and correlation. |
| ENG-041 | Institutional Alpha Score Engine | Ranks strategy quality using institutional validation dimensions. |

### 5.5 Strategy, Genome, and Validation

| ID | Component | Canonical responsibility |
|---|---|---|
| ENG-042 | Strategy Engine | Defines and evaluates strategy logic. |
| ENG-043 | Strategy Selection Engine | Selects strategies suitable for current market and account context. |
| ENG-044 | Backtesting Engine | Runs reproducible historical simulations. |
| ENG-045 | Walk-Forward Engine | Measures out-of-sample stability through rolling validation. |
| ENG-046 | Monte Carlo Validation Engine | Tests robustness under randomized execution and sequence assumptions. |
| ENG-047 | Robustness Analysis Engine | Evaluates parameter, regime, session, and data sensitivity. |
| ENG-048 | Bias Detection Engine | Checks leakage, look-ahead, overfitting, unrealistic fills, and sample weakness. |
| ENG-049 | Genome Engine | Represents, evaluates, and manages strategy genomes. |
| ENG-050 | Evolution Engine | Creates and evaluates mutations and generations. |
| ENG-051 | Campaign Management Module | Manages hypotheses, campaigns, generations, and research lifecycle. |
| ENG-052 | Genome Deck | Displays up to 1000+ active strategies as categorized galaxy clusters. |
| ENG-053 | Replay Engine | Replays historical market and intelligence events. |
| ENG-054 | Validation Pipeline | Controls the complete qualification path before live eligibility. |
| ENG-055 | Strategy Vault | Stores qualified, restricted, testing, and retired strategies. |

### 5.6 Alpha, Edge, and Learning

| ID | Component | Canonical responsibility |
|---|---|---|
| ENG-056 | Alpha Intelligence & Edge Decay Engine (AIDE) | Measures edge health, persistence, drift, decay, and expected lifetime. |
| ENG-057 | Edge Attribution Engine | Attributes performance to price, liquidity, options, macro, timing, and other factors. |
| ENG-058 | Alpha Drift Engine | Detects statistical, feature, liquidity, options, session, and regime drift. |
| ENG-059 | Survivability Engine | Estimates failure, recovery, and remaining edge lifetime. |
| ENG-060 | Mutation Advisor | Recommends evidence-based genome or engine improvements. |
| ENG-061 | Retirement & Resurrection Engine | Retires decayed strategies and detects conditions for reactivation. |
| ENG-062 | Portfolio Alpha Monitor | Tracks combined elite-genome health, correlation, and shared weakness. |
| ENG-063 | Meta Learning Engine | Learns which engines and strategies perform best under which conditions. |
| ENG-064 | Failure Memory Engine | Stores and retrieves comparable historical failures. |
| ENG-065 | Signal Outcome Learning Engine | Tracks signal outcomes and feeds learning/calibration. |
| ENG-066 | Post-Signal Review Engine | Classifies signal quality and produces improvement records. |
| ENG-067 | Instrument-Specific Calibration Engine | Separates NQ and GC behavior, thresholds, and strategy compatibility. |

### 5.7 Risk, Accounts, and Trade Control

| ID | Component | Canonical responsibility |
|---|---|---|
| ENG-068 | Risk Management Engine | Enforces deterministic account, drawdown, R:R, and exposure rules. |
| ENG-069 | Risk Intelligence Engine | Produces broader risk context and warning analysis. |
| ENG-070 | Account Management Engine | Coordinates funded and broker account profiles. |
| ENG-071 | Funded Account Rules Engine | Validates signals/trades against confirmed funded-account rules. |
| ENG-072 | Account Rule Validation Engine | Applies selected account rules to actionable decisions. |
| ENG-073 | Account-Aware Signal Engine | Recalculates signal details for the selected account. |
| ENG-074 | Adaptive Capital Allocation Engine | Provides focus/allocation guidance without executing trades. |
| ENG-075 | Rule Violation Prediction Engine | Predicts likely account-rule violations before confirmation. |
| ENG-076 | Trader Behavior Engine | Analyzes user execution behavior and decision patterns. |
| ENG-077 | Daily Trade Governor Engine | Counts confirmed trades and enforces account-specific daily limits. |
| ENG-078 | Daily Profit Target Engine | Protects achieved daily target and controls further actionability. |
| ENG-079 | Reward-to-Risk Validation Engine | Enforces 1:1 or 1:2 signal/trade R:R constraints. |
| ENG-080 | Position Validation Engine | Validates actual entry, stop, targets, quantity, and account risk. |
| ENG-081 | PnL Service | Calculates actual realized and unrealized PnL from fills and costs. |

### 5.8 Signal and Trade Intelligence

| ID | Component | Canonical responsibility |
|---|---|---|
| ENG-082 | Signal Intelligence Engine | Creates structured signal candidates from validated intelligence. |
| ENG-083 | Signal QA Engine | Performs final structural and quality checks. |
| ENG-084 | Trade Quality Engine | Evaluates whether a technically valid signal remains a good actual trade. |
| ENG-085 | Setup Maturity Engine | Measures whether a setup is forming, ready, late, or invalid. |
| ENG-086 | Execution Timing Engine | Evaluates entry timing and execution window. |
| ENG-087 | Opportunity Cost Engine | Compares available opportunities and attention cost. |
| ENG-088 | Signal Decay Engine | Tracks time, price, regime, and volatility-based signal expiry. |
| ENG-089 | Pre-Signal Formation Engine | Identifies developing setups before final confirmation. |
| ENG-090 | Late Entry Detection Engine | Detects when price movement makes the original setup unattractive. |
| ENG-091 | Multi-Timeframe Alignment Engine | Measures agreement and conflict across timeframes. |
| ENG-092 | Signal Blacklist Rules | Hard-blocks known dangerous or unsuitable conditions. |
| ENG-093 | News Risk Engine | Produces news-risk level, score, risk window, and action recommendation. |

### 5.9 Data, Historical, and Infrastructure

| ID | Component | Canonical responsibility |
|---|---|---|
| ENG-094 | Data Engine | Collects, validates, normalizes, and routes data. |
| ENG-095 | Market Data Pipeline | Moves live and historical futures, options, and context data. |
| ENG-096 | Feature Engine | Creates standardized base, derived, and composite features. |
| ENG-097 | Feature Store | Single source of truth for versioned features. |
| ENG-098 | Canonical Intelligence Object | Standard engine-to-engine intelligence contract. |
| ENG-099 | Event Bus | Coordinates immutable, versioned, asynchronous domain events. |
| ENG-100 | Background Workers | Run imports, backtests, AI jobs, compilation, and repair. |
| ENG-101 | Historical Data Manager | Catalogues, validates, repairs, serves, and archives existing datasets. |
| ENG-102 | Historical Data Creator | Continuously builds SixEyes-owned history from live data. |
| ENG-103 | Historical Compiler | Compiles raw/normalized events into research-ready datasets. |
| ENG-104 | Bar Builder | Builds time-based bars from trusted base events. |
| ENG-105 | Session Compiler | Creates session summaries, profiles, and contextual records. |
| ENG-106 | Data Validation Engine | Checks structure, order, continuity, and field validity. |
| ENG-107 | Data Quality Engine | Scores dataset completeness, ordering, validity, and provenance. |
| ENG-108 | Data Repair Engine | Repairs recoverable issues without fabricating market events. |
| ENG-109 | Provider Cost Manager | Tracks provider and infrastructure costs. |
| ENG-110 | Provider Capability Manager | Tracks verified provider capabilities and restrictions. |
| ENG-111 | License Compliance Engine | Enforces storage, export, retention, research, and redistribution rights. |
| ENG-112 | Infrastructure Intelligence Engine | Monitors system resources and operational health. |

### 5.10 Plugin and AI Infrastructure

| ID | Component | Canonical responsibility |
|---|---|---|
| ENG-113 | Plugin Registry | Catalogues installed, required, and available plugins. |
| ENG-114 | Plugin Adapter Layer | Normalizes provider-specific integrations. |
| ENG-115 | Data Router | Routes each data type to primary and fallback providers. |
| ENG-116 | Credential Vault | Encrypts, masks, rotates, validates, and audits secrets. |
| ENG-117 | AI Provider Registry | Catalogues configured AI providers. |
| ENG-118 | AI Model Registry | Catalogues models, capabilities, health, and assigned roles. |
| ENG-119 | AI Model Router | Routes capability requests to primary and fallback models. |
| ENG-120 | Free-Tier Recommendation AI | Suggests plugin/model improvements; never applies changes. |
| ENG-121 | Rules Recommendation Engine | Provides deterministic fallback recommendations. |
| ENG-122 | Funded Account Rules AI | Researches public funded-account rules for user review. |
| ENG-123 | AI Model Intelligence & Recommendation Engine | Recommends routing and model changes. |
| ENG-124 | Plugin Intelligence & Recommendation Engine | Recommends provider and plugin changes. |
| ENG-125 | AI Model Health Monitor | Tracks latency, validity, quota, errors, and deprecation. |

### 5.11 AI, Knowledge, and Research

| ID | Component | Canonical responsibility |
|---|---|---|
| ENG-126 | AI Framework | Coordinates specialized AI roles and structured outputs. |
| ENG-127 | AI Analyst Engine | Produces analysis and explanations. |
| ENG-128 | AI Coach Engine | Suggests research and improvement opportunities. |
| ENG-129 | AI Research Journal Engine | Stores structured research observations and decisions. |
| ENG-130 | Global Knowledge Engine | Stores reusable domain knowledge and research principles. |
| ENG-131 | Research Operating System | Manages hypotheses, experiments, validation, and knowledge extraction. |
| ENG-132 | Knowledge Curator | Maintains quality, provenance, and confidence of knowledge. |
| ENG-133 | AI News Summarizer | Creates concise NQ/GC news summaries with uncertainty. |

---

## 6. Canonical Signal-to-Trade Lifecycle

```text
Market and context data
→ Feature Store
→ Market / Options / News / Memory engines
→ Strategy selection
→ Negative evidence and conflict checks
→ Signal QA
→ Account selection
→ Account-aware risk and news validation
→ God Engine final signal decision
→ Signal displayed as AVAILABLE / WATCHING / BLOCKED / RESEARCH ONLY
→ User chooses TAKE TRADE / WATCH / IGNORE
→ Actual position details entered
→ Position and account rules revalidated
→ User confirms trade
→ Trade record created
→ Active PnL, trailing suggestions, news alerts, and modifications
→ Trade closes
→ Signal outcome and actual trade outcome stored separately
→ Post-signal review and learning
```

### Permanent rule

```text
SIGNAL GENERATED ≠ TRADE TAKEN
```

---

## 7. Account Management Index

```text
Account Management
├── Funded Accounts
│   ├── Provider and variant selection
│   ├── Free-tier Funded Account Rules AI
│   ├── User review and editing
│   ├── Rule versioning
│   ├── Change detection
│   └── Account-aware signal validation
└── Broker Accounts
    ├── Credential Vault integration
    ├── Balances and positions
    ├── User-defined risk limits
    ├── Permissions
    └── Broker health
```

Only confirmed trades count toward account-specific daily trade limits.

---

## 8. Historical Data Management Index

```text
Historical Data Management
├── Historical Data Manager
│   ├── Dataset catalog
│   ├── Imports and purchases
│   ├── Validation, quality, and repair
│   ├── Contract-roll policies
│   ├── Replay and backtest readiness
│   └── Storage and retention
└── Historical Data Creator
    ├── Live tick, quote, trade, and DOM capture
    ├── Options and news capture
    ├── Signal, trade, genome, God Engine, risk, and account history
    ├── Raw → normalized → compiled pipeline
    └── Daily compilation and catalog registration
```

Historical sources remain distinct:

```text
Provider Historical Data
SixEyes Live-Captured Historical Data
SixEyes Derived Historical Data
```

---

## 9. News Intelligence Index

- World Monitor is one plugin, not the sole source.
- Additional sources include GDELT, RSS, official government and central-bank feeds, economic calendars, exchange notices, and custom feeds.
- Every actionable signal displays News Risk.
- Critical active risk windows may hard-block entry.
- News Risk continues updating for active trades.

---

## 10. Plugin and Provider Index

| Category | Primary candidate | Typical role |
|---|---|---|
| Live futures data | Rithmic | Primary live NQ/GC ticks, quotes, trades, and DOM |
| Historical data | dxFeed | Bars, ticks, replay, options, and selected depth history |
| Options/dealer analytics | MenthorQ | GEX, gamma, dealer levels, and volatility analytics where integration permits |
| News and geopolitical aggregation | World Monitor | One source within News Intelligence |
| AI providers | Configurable | Reasoning, fast, embeddings, vision, coding, and free-tier recommendation roles |

All integrations use adapters, routing, health monitoring, capability verification, licensing records, and the Credential Vault.

---

## 11. Canonical Data and Persistence Index

```text
PostgreSQL
→ accounts, signals, trades, strategies, genomes, decisions, jobs, metadata, audit

TimescaleDB or partitioned time-series storage
→ high-volume time-series metadata where appropriate

Parquet + Zstandard
→ bars, ticks, trades, DOM, options snapshots, replay partitions

Redis / Event Bus
→ current-session state, queues, live updates, and background jobs

Vector store
→ Market Memory, Failure Memory, journal, and knowledge retrieval
```

Raw data is immutable; derived data is versioned.

---

## 12. Frontend Terminal Index

Canonical visual direction:

- Dark purple and lime-green original command terminal.
- Bold, readable typography; no tiny thin text.
- Inspired by professional command-deck layouts without copying Algory.
- NQ and GC only.

Primary modules:

```text
DECK
SIGNALS
CONTROL
VAULT
GENOME DECK
ACCOUNTS
MAP
NEWS
HISTORICAL DATA
INSIGHTS
SETTINGS
DIAG
```

Genome Deck displays up to 1000+ active strategies as categorized galaxy clusters.

---

## 13. API and Event Index

Core API groups:

```text
/auth
/accounts
/funded-rules
/broker-accounts
/signals
/trades
/news
/historical
/plugins
/ai-models
/provider-management
/campaigns
/generations
/genomes
/validation
/replay
/research
/knowledge
/settings
/system
```

Core event families:

```text
MarketUpdated
FeaturesComputed
NewsRiskUpdated
SignalGenerated
SignalSelected
SignalIgnored
TradeConfirmed
TradeModified
TradeClosed
AccountRuleUpdated
FundedRuleChangeDetected
GenomeCreated
GenomeMutated
ValidationCompleted
GodDecisionCreated
HistoricalDatasetCreated
ProviderHealthChanged
RecommendationCreated
```

Events are immutable, versioned, idempotent, auditable, and carry correlation IDs.

---

## 14. AI Authority Index

### AI may

- Explain signals and decisions.
- Summarize news and research.
- Suggest plugins and models.
- Research funded-account public rules.
- Recommend benchmarks, improvements, and new ideas.

### AI may not

- Execute trades.
- Silently alter live positions.
- Silently change funded-account rules.
- Purchase subscriptions.
- Replace providers or models automatically.
- Alter hard risk rules.
- Access raw credentials.

Deterministic risk and account enforcement remain operational when AI is unavailable.

---

## 15. Freeze Registry

| Freeze | Version | Scope |
|---|---:|---|
| Plugin & AI Infrastructure | v2.3 | Plugins, AI models, Credential Vault, recommendation services |
| Historical Data Management | v2.4 / consolidated v2.6 | Historical Data Manager and Creator |
| Infrastructure & Provider Management | v2.5 | Costs, capabilities, licensing, procurement, health |
| News / Signal-to-Trade / Account-Aware Architecture | v2.8 | News Risk, manual trade selection, funded/broker account rules |

New changes must extend these freezes or create a versioned superseding freeze.

---

## 16. Legacy Source Mapping

The legacy files remain valuable source material but are not automatically canonical.

Key recovered legacy families:

- Master Blueprint and Project Foundation volumes.
- Volumes 1–16.
- Software Architecture Bible parts.
- Engine inventories and engine suggestion files.
- Signal accuracy improvement notes.
- UI/UX and terminal concepts.
- Database, backend, API, event bus, data engine, and feature-store specifications.

Legacy content must be classified as:

```text
ADOPT
MERGE
SUPERSEDE
ARCHIVE
CONFLICT
NEEDS REVIEW
```

---

## 17. Known Legacy Conflicts to Resolve

1. Legacy UI uses cyan/blue; current frozen UI uses lime green and dark purple.
2. Some legacy documents mention future multi-market expansion; current MVP is strictly NQ and GC.
3. Legacy architecture sometimes treats a generated signal as the final user action; current architecture separates Signal and Trade.
4. Legacy account architecture is generic; current architecture separates funded and broker accounts.
5. Legacy news handling is mainly macro-event based; current architecture adds World Monitor and full News Intelligence.
6. Legacy historical architecture focuses on import/replay; current architecture adds the Historical Data Creator.
7. Some engine inventories combine engines, services, layers, and UI components; this index classifies them by responsibility.

---

## 18. Required Audit Outputs

The old-file audit must produce:

- Complete file inventory.
- Duplicate report.
- Engine crosswalk.
- Terminology conflict report.
- Formula conflict report.
- UI conflict report.
- Missing implementation report.
- Deprecated-document list.
- Adopt/Merge/Supersede/Archive decision for every file.
- Final canonical folder structure.
- Updated Master Architecture Index.

---

## 19. Implementation Order

```text
1. Repository and environment foundation
2. Authentication and Credential Vault
3. Database, event bus, and observability
4. Plugin/provider registries and mock adapters
5. Historical Data Manager
6. Historical Data Creator
7. Feature Store and market intelligence basics
8. Accounts, funded rules, and deterministic risk
9. Signal lifecycle and manual Trade workflow
10. News Risk and News Intelligence
11. Strategy, genome, validation, and Genome Deck
12. God Engine MVP and explainability
13. AI model routing and recommendation services
14. Full replay, learning, memory, and advanced engines
```

---

## 20. Current Status

This is the initial unified Master Architecture Index based on the current frozen ZIP and recovered legacy architecture references.

It becomes fully authoritative after the complete old-file archive is inventoried and every legacy file receives an audit disposition.
