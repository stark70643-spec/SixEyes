# Trade Management Pipeline Integration Test Requirements

Future executable tests must prove:

- expired Signal cannot create a Trade,
- concurrent confirmations create one Trade,
- Trade creation and Signal consumption commit atomically,
- cancelled confirmation creates no Trade and consumes nothing,
- confirmed Trade increments default Trade count once,
- manual entry fill opens an awaiting Trade,
- duplicate fill does not change quantity twice,
- partial exit updates quantity, PnL, Account state, and lifecycle atomically,
- exit over open quantity is rejected,
- final exit closes the Trade,
- Signal expiry after confirmation does not close the Trade,
- theoretical Signal outcome remains independent,
- corrected fill creates a new PnL snapshot and Account recomputation,
- material correction preserves original Trade,
- report totals reconcile to included Trade IDs,
- user isolation prevents cross-user Trade access,
- no Trade service emits a broker order command.
