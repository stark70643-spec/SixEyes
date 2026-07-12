# Research, Strategy, and Genome Pipeline Integration Test Requirements

Future executable tests must prove:

- Strategy version cannot mutate after approval,
- Genome mutation creates new identity and lineage,
- invalid Genome never enters backtest,
- Campaign uses exact historical manifests,
- failed/backtest-invalid Genomes remain recorded,
- train/validation/test boundaries prevent leakage,
- validation hard failure blocks promotion,
- Shadow Genome cannot produce tradable Signal,
- Limited Genome restrictions reach Signal eligibility,
- Active Genome still passes Stage 9 and Stage 12 gates,
- decay state can block new production eligibility,
- retirement preserves historical Signals and Trades,
- Failure Memory search affects Campaign selection transparently,
- Genome Deck snapshot matches registry state,
- 1,000-node snapshot validates,
- Genome Deck actions cannot mutate Strategy/Genome state directly.
