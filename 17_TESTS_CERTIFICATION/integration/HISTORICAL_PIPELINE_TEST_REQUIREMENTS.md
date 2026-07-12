# Historical Pipeline Integration Test Requirements

Future executable tests must prove:

- repeated import is idempotent,
- repeated capture event is deduplicated,
- raw partition closes with stable checksum,
- restart resumes from checkpoint,
- incomplete partition is recovered or quarantined,
- gap record is created after unrecoverable loss,
- quality failure blocks READY state,
- repair creates a new dataset version,
- mixed-provider repair is disclosed,
- raw source is not overwritten,
- replay ordering is deterministic,
- future data is not injected,
- Signal expiry and Trade fills replay separately,
- license restriction blocks prohibited export,
- warning propagation reaches backtest results.
