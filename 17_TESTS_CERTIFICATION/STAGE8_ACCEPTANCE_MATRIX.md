# Canonical Document Construction — Stage 8 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE8-001`  
**Status:** `FROZEN — RC1`
## Account separation and authority

- [ ] Funded and Broker Accounts remain separate.
- [ ] Broker connection does not enable automatic execution.
- [ ] Credential plaintext never enters Account contracts.
- [ ] Strictest valid restriction wins.
- [ ] God Engine and AI cannot override Account or Risk blocks.
- [ ] Only confirmed Trades count by default.

## Funded Rule Profiles

- [ ] Provider/program/variant/stage are versioned.
- [ ] Critical rules require source-backed user verification.
- [ ] Unknown critical rules block activation.
- [ ] Critical source conflict blocks activation.
- [ ] Existing profiles never change silently.
- [ ] Historical profiles remain reproducible.
- [ ] Drawdown algorithm is explicit rather than label-only.

## Funded Rules AI

- [ ] Official sources outrank third-party sources.
- [ ] AI output is schema-validated.
- [ ] Every field includes sources, dates, and confidence.
- [ ] AI cannot activate or supersede a profile.
- [ ] AI cannot invent a missing rule.
- [ ] Prompts contain no credentials.
- [ ] Meaningful changes create review candidates.

## Broker Accounts

- [ ] External Account identity is masked.
- [ ] Margin and commission data carry source and freshness.
- [ ] Stale required margin blocks margin-dependent sizing.
- [ ] Order-routing permission remains disabled by Constitution.
- [ ] User limits may be stricter than broker limits.

## Account Rule Engine

- [ ] Account status and Rule Profile validity run first.
- [ ] Missing critical inputs fail closed.
- [ ] Every rule decision includes reason codes and versions.
- [ ] Provider extensions are deterministic and versioned.
- [ ] Historical replay uses historical profile versions.

## Risk and sizing

- [ ] Entry, stop, and targets are tick-aligned.
- [ ] Risk per contract uses Instrument Registry point value.
- [ ] Cost-adjusted risk includes estimated costs and stop slippage.
- [ ] TP1 reward-to-risk is at least 1.
- [ ] Position size never rounds upward.
- [ ] Unverified budget or cap blocks sizing.
- [ ] Zero safe contracts produces BLOCK.
- [ ] Suggested contracts never exceed maximum.
- [ ] Actual TAKE TRADE values are revalidated.

## Daily Governor

- [ ] Provider trading date is explicit.
- [ ] Daily loss formula comes from Rule Profile.
- [ ] Drawdown algorithm is versioned.
- [ ] Realized/unrealized inclusion is explicit.
- [ ] Signal generation does not consume Trade count.
- [ ] Profit lock cannot auto-close a Trade.
- [ ] Stale Daily State blocks or requires review.
- [ ] Breach history is append-only.

## Account-aware Signal validation

- [ ] No selected Account means no Account-valid TAKE TRADE.
- [ ] Account decision expires after material state changes.
- [ ] Signal expiry overrides prior Account approval.
- [ ] Required fired-Signal Account details are present.
- [ ] Account validity remains separate from market validity.
