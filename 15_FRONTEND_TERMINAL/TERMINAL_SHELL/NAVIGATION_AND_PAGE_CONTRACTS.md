# Terminal Navigation and Page Contracts

**Document ID:** `SIXEYES-TERMINAL-NAV-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Primary navigation

```text
Command Center
Markets
Signals
Trades
Accounts
Risk
MIP
Options
News
Genome Deck
Research Lab
Historical Data
God Control Center
Settings
Reports
Audit
System Health
```

## Page contract

Every page declares:

```text
page_id
title
route
required_permissions
required_capabilities
primary_data_contracts
realtime_topics
loading_state
empty_state
degraded_state
error_state
actions
confirmation_requirements
accessibility_requirements
audit_events
```

## Global shell

The shell includes:

- selected environment,
- selected market/instrument,
- selected Account,
- live/replay state,
- provider and capability health,
- News risk banner,
- runtime-control banner,
- clock and timezone,
- notification center,
- command palette,
- user/session menu.

## Safety rules

- production and replay are visually distinct,
- Account selection is explicit before Trade confirmation,
- runtime block is visible globally,
- stale data has persistent indicator,
- destructive actions require confirmation,
- no page can conceal a hard block,
- no direct order-routing control exists.
