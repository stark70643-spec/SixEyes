# God Control Center Frontend Behavior

**Document ID:** `SIXEYES-UI-GOD-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Theme

- dark-purple foundation,
- lime-green primary highlights,
- bold readable typography,
- high contrast,
- original SixEyes visual identity.

## Views

- Supervisory Overview,
- God Decisions,
- Evidence Trust,
- Conflict Desk,
- Engine Health,
- Runtime State,
- Kill Switches,
- Drift and Failures,
- Governance Approvals,
- Rollback and Recovery,
- Evolution Recommendations,
- Audit Trace.

## Decision card

Show:

- APPROVE / CAUTION / REJECT / REVIEW,
- God Score,
- confidence ceiling,
- strongest support,
- strongest opposition,
- hard blocks checked,
- health degradations,
- conflicts,
- missing evidence,
- policy version,
- expiry countdown.

## Health map

Display health by:

- market,
- domain,
- capability,
- provider,
- plugin,
- model,
- dataset,
- Strategy,
- Account dependency.

Color is never the only state indicator.

## Kill-switch UX

Activation requires:

- scope selection,
- target state,
- reason,
- impact preview,
- typed confirmation for high-impact scopes,
- approval check,
- final confirmation.

Release requires recovery evidence.

## Open Trade warning

The UI explicitly states that runtime controls do not close or modify open Trades.

## Evolution recommendations

Recommendations have no production-apply button.

They may create a research Campaign request.

## Accessibility

- keyboard navigation,
- large controls,
- text state labels,
- screen-reader summaries,
- reduced motion,
- confirmation dialogs,
- audit-visible actions.
