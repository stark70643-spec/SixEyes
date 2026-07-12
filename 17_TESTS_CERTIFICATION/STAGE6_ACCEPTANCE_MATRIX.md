# Canonical Document Construction — Stage 6 Acceptance Matrix

**Document ID:** `SIXEYES-TEST-STAGE6-001`  
**Status:** `FROZEN — RC1`
## Authority

- [ ] Options intelligence cannot create or modify a Trade.
- [ ] Missing options values remain missing.
- [ ] Provider-derived and SixEyes-derived values remain separate.
- [ ] Dealer-position assumptions are explicit.
- [ ] No methodology is presented as universal fact.

## Contract identity

- [ ] Every option resolves to an actual underlying futures contract.
- [ ] Expiration uses an exact timestamp.
- [ ] Exercise and settlement styles are explicit.
- [ ] Unknown provider symbols are quarantined.
- [ ] Continuous futures symbols do not replace actual underlying contract IDs.
- [ ] Contract economics are Registry data.

## Chain normalization

- [ ] Chain snapshots preserve field timestamps.
- [ ] Chain completeness is calculated.
- [ ] OI stores its as-of timestamp.
- [ ] Volume and OI are separate.
- [ ] Partial chains remain partial.
- [ ] Crossed/locked/stale quotes are labeled.
- [ ] Duplicate detection includes option type and underlying contract.

## Greeks and IV

- [ ] Model compatibility is checked.
- [ ] Time-to-expiry uses exact expiration.
- [ ] Greek units are explicit.
- [ ] IV solver failure produces null plus reason.
- [ ] Provider and SixEyes Greeks remain separate.
- [ ] Near-expiry numerical warnings are exposed.

## Exposures

- [ ] Raw exposure and signed dealer exposure are separate.
- [ ] Dealer sign may remain UNKNOWN.
- [ ] Valid zero and unavailable are distinct.
- [ ] Methodology, unit, reference price, scope, and completeness are stored.
- [ ] Vanna and Charm units include volatility/time convention.
- [ ] Aggregation exposes excluded contracts.

## Dealer assumptions and levels

- [ ] OI is not treated as proof of dealer sign.
- [ ] Multi-scenario output is supported.
- [ ] Sign confidence and exposure confidence are separate.
- [ ] Dealer levels expose source and methodology.
- [ ] Gamma flip is methodology-dependent.
- [ ] Provider levels remain provider-derived.

## Regimes, 0DTE, and flow

- [ ] Regimes preserve component dimensions and conflicts.
- [ ] 0DTE uses exchange trading date and exact expiry timestamp.
- [ ] Expired options leave live exposure.
- [ ] Flow classification does not imply participant identity.
- [ ] Opening/closing remains inferred until confirmed.
- [ ] One large trade cannot independently authorize a Signal.

## Quality and degraded modes

- [ ] Strategy declares required options capabilities.
- [ ] Required capability failure blocks ACTIVE + TRADABLE.
- [ ] OI, quote, underlying, Greek, and level freshness are separate.
- [ ] Provider conflicts remain visible.
- [ ] Critical methodology conflict blocks certification.

## Replay

- [ ] Historical provider analytics are preserved.
- [ ] Recalculation creates a new derived dataset.
- [ ] Historical OI uses historical as-of time.
- [ ] Current models are not injected into historical time.
- [ ] 0DTE replay requires sufficient timestamp resolution.
