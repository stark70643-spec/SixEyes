# Strategy and Campaign Pipeline Integration Test Requirements

Future executable tests must prove:

- Campaign manifests freeze datasets, versions, and seeds,
- identical Campaign manifests reproduce identical founding populations,
- mutation and crossover are deterministic,
- invalid Genomes are recorded,
- evaluation jobs are idempotent,
- backtest and replay use the same strategy logic,
- future leakage is detected,
- fitness hard gates block composite selection,
- Pareto and diversity selection are reproducible,
- survivors and elites preserve lineage,
- Validation Gateway blocks weak candidates,
- Vault promotion requires approval,
- activation requires current capability health,
- retired strategies remain historical,
- Genome Deck renders 1,000+ nodes without DOM-per-node architecture,
- Genome Deck contains no execution control,
- strategy evaluation cannot create a Trade.
