# Options Pipeline Integration Test Requirements

Future executable tests must prove:

- provider symbol resolves to canonical option and underlying contract,
- duplicate chain snapshots are idempotent,
- partial chains remain marked partial,
- OI retains historical as-of timestamp,
- provider and SixEyes Greeks remain separate,
- Black-76 is used only when contract assumptions permit it,
- IV non-convergence is explicit,
- unsigned exposure does not become signed without dealer assumption,
- valid zero and unavailable remain distinct,
- strategy-required options loss blocks Signal activation,
- optional options loss creates declared degraded mode,
- 0DTE freshness windows are shorter,
- expired options leave active exposure,
- multi-provider methodology conflicts remain visible,
- options evidence reaches Market State and Context,
- no options artifact creates a Trade.
