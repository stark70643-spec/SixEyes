# Options Freshness, Quality, and Degraded Modes

**Document ID:** `SIXEYES-OPT-QUALITY-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Quality dimensions

```text
CONTRACT_IDENTITY
CHAIN_COMPLETENESS
QUOTE_VALIDITY
UNDERLYING_ALIGNMENT
TIMESTAMP_ALIGNMENT
OPEN_INTEREST_FRESHNESS
VOLUME_VALIDITY
IV_VALIDITY
GREEK_VALIDITY
METHODOLOGY_VALIDITY
PROVIDER_HEALTH
LICENSE_VALIDITY
CHECKSUM_VALIDITY
```

## Freshness families

Different fields have different freshness:

- quotes,
- trades,
- underlying reference,
- IV,
- Greeks,
- OI,
- provider GEX,
- dealer levels,
- flow analytics.

A chain cannot use one generic timestamp for all semantic freshness.

## Degraded states

```text
NO_OPTIONS_PROVIDER
PARTIAL_CHAIN
STALE_QUOTES
STALE_UNDERLYING
STALE_OPEN_INTEREST
MISSING_GREEKS
MISSING_HIGHER_ORDER_GREEKS
METHODOLOGY_CONFLICT
PROVIDER_DISAGREEMENT
RATE_LIMITED
ENTITLEMENT_MISSING
LICENSE_RESTRICTED
MODEL_FAILURE
IV_NON_CONVERGENCE
```

## Strategy policy

Every strategy declares:

```text
options_required
required_options_capabilities
minimum_chain_completeness
maximum_quote_age
maximum_underlying_age
maximum_oi_age
allowed_degraded_states
```

If required options conditions fail, the Signal cannot become `ACTIVE + TRADABLE`.

## Conservative confidence

Options confidence is capped by:

- chain completeness,
- quote quality,
- underlying freshness,
- methodology confidence,
- dealer-sign confidence,
- provider health.

## Multi-provider conflicts

Provider conflicts remain visible.

Resolution may use:

- contract identity,
- freshness,
- verified methodology,
- field provenance,
- historical reliability.

Critical unresolved conflict blocks certification.

## UI

The terminal shows:

- source,
- last update,
- chain completeness,
- OI as-of,
- methodology,
- dealer assumption,
- quality,
- warnings,
- unavailable fields.
