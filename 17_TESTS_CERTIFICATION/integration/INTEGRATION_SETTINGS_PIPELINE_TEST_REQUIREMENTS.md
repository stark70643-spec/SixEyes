# Integration and Settings Pipeline Test Requirements

Future executable tests must prove:

- secret entry goes directly to Credential Vault,
- frontend cannot retrieve secret plaintext,
- invalid credential prevents activation,
- missing entitlement prevents route eligibility,
- invalid licensing prevents route eligibility,
- provider health degradation updates capability routes,
- fallback activates only under approved degraded mode,
- route switch is audited,
- plugin disable preserves history,
- model fallback is visible,
- Recommendation AI outage leaves deterministic comparator available,
- accepted recommendation does not auto-activate,
- provider profile unverified fields remain unknown,
- cost totals exclude or flag unknown items,
- broker plugin remains read-only,
- no integration/model settings action can enable order routing.
