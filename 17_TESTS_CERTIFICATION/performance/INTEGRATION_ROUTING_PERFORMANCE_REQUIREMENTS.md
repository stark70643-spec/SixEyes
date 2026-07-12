# Integration Routing Performance Requirements

Benchmark:

- 1,000 capability routes,
- 100 plugin instances,
- 100 AI model profiles,
- simultaneous health changes,
- credential revocation fan-out,
- entitlement expiry,
- fallback selection,
- settings overview aggregation,
- recommendation comparison.

Critical requirement:

A revoked credential, invalid entitlement, or blocking runtime directive must prevent subsequent route resolution.

Numeric latency targets must be benchmarked and approved.
