# SixEyes Account Management and Deterministic Risk Architecture

**Document ID:** `SIXEYES-ACCOUNT-RISK-ARCH-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Accounts and Deterministic Risk`

---

## 1. Purpose

This domain determines whether a Signal is compatible with a selected Account and whether a proposed position satisfies every applicable Account, user-risk, News, instrument, and platform safety rule.

It may calculate, warn, block, and prepare a user-confirmation form.

It may not place, route, modify, or close a Trade automatically.

---

## 2. Canonical account split

```text
ACCOUNT MANAGEMENT
├── FUNDED ACCOUNTS
└── BROKER ACCOUNTS
```

Every actionable Signal is evaluated against exactly one selected Account context.

---

## 3. Permanent distinctions

```text
Market validity ≠ Account compatibility
Account compatibility ≠ Risk approval
Risk approval ≠ Trade confirmation
Suggested contracts ≠ Actual contracts
Funded-rule research ≠ Activated Rule Profile
AI extraction ≠ Verified rule
Broker connection ≠ Order execution
Generated Signal ≠ Confirmed Trade
```

Only confirmed Trades count toward Account trade-count rules unless a provider's verified rule explicitly defines another event.

---

## 4. Hard authority order

```text
Security and Credential Vault
→ Licensing and entitlements
→ Instrument Registry
→ Active Account Rule Profile
→ User Risk Policy
→ Daily Governor
→ News and session policy
→ Position proposal validation
→ User confirmation
```

God Engine, MIP, Strategy Engine, AI models, and recommendation systems cannot override a hard block.

---

## 5. Account lifecycle

```text
DRAFT
RULES_RESEARCHING
RULES_REVIEW_REQUIRED
CONFIGURED
ACTIVE
DEGRADED
PAUSED
BREACHED
CLOSED
ARCHIVED
```

A Signal cannot become Account-tradable when the selected Account is not `ACTIVE`.

---

## 6. Required Account context

```text
account_id
account_type
display_name
provider
program_or_broker
variant
stage
status
currency
active_rule_profile_id
active_rule_profile_version
risk_policy_id
daily_state_id
connection_status
credential_reference
permissions
last_verified_at
warnings
```

Credential plaintext is never part of the Account context.

---

## 7. Effective-rule principle

The effective restriction is the strictest applicable restriction among:

```text
provider/program rule
broker restriction
user risk policy
strategy limit
instrument limit
platform safety limit
```

A less restrictive source cannot weaken a stricter valid source.

---

## 8. Fail-closed conditions

Block new Account-aware activation when any critical condition is true:

- missing or unverified Rule Profile,
- expired Rule Profile,
- unresolved critical source conflict,
- Account not ACTIVE,
- Account breach,
- daily loss exhausted,
- drawdown buffer exhausted,
- trade count exhausted,
- contract cap exhausted,
- prohibited instrument,
- prohibited session,
- prohibited News window,
- prohibited overnight/weekend behavior,
- stale balance or margin data where required,
- unverified instrument economics,
- invalid reward-to-risk,
- unavailable deterministic risk input.

---

## 9. State and audit

Every rule evaluation stores:

- exact rule versions,
- Account snapshot,
- Signal snapshot,
- risk inputs,
- calculated values,
- decision,
- reason codes,
- warnings,
- created time,
- expiry,
- correlation and audit references.

The system must reconstruct why a Signal was allowed or blocked at a historical time.
