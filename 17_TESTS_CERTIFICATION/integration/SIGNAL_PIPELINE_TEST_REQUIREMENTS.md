# Signal Pipeline Integration Test Requirements

Future executable tests must prove:

- Strategy evaluation creates one idempotent candidate,
- QA rejects invalid geometry and R:R,
- negative evidence reaches fired payload,
- stale MIP, News, Account, Risk, or God decisions block activation,
- Account/Risk/News hard blocks cannot be overridden,
- activation transaction creates lifecycle, payload, event, and audit together,
- duplicate activation cannot create duplicate fired Signals,
- expiry timer removes Signal from tradable queue,
- price-based expiry is deterministic,
- invalidation is distinct from expiry,
- WATCH and IGNORE do not create Trades,
- TAKE TRADE performs fresh validation,
- confirmation and expiry race cannot both succeed,
- duplicate confirmation creates one Trade,
- consumed Signal cannot create a second ordinary Trade,
- expiry after confirmation does not close the Trade,
- theoretical outcome continues after confirmation,
- theoretical outcome never changes Account state,
- full fired payload contains all required sections,
- no Signal component emits an order-routing command.
