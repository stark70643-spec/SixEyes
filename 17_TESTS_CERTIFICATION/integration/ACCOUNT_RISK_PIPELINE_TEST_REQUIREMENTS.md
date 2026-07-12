# Account and Risk Pipeline Integration Test Requirements

Future executable tests must prove:

- Funded Rule AI cannot activate a profile,
- critical unknown rules prevent Funded Account activation,
- source change creates a candidate profile rather than mutating active rules,
- Broker credential plaintext never reaches Account APIs,
- strictest provider/user/strategy limit wins,
- duplicate confirmed-Trade events do not double-count daily Trades,
- Signal generation, watching, ignoring, expiry, and invalidation do not consume Trade count,
- daily loss and drawdown calculations use the effective profile version,
- stale Account data blocks risk-dependent approval,
- position sizing uses current Instrument Registry economics,
- cost and slippage assumptions are included,
- actual TAKE TRADE details are revalidated,
- Account approval expires after a confirmed Trade or state change,
- expired Signal cannot remain tradable because of previous Account approval,
- replay reconstructs the historical Account and Rule Profile decision,
- no Account or Risk service emits an order-routing command.
