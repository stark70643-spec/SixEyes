# Trade Reporting Performance Requirements

Benchmark:

- 1,000 Trades,
- 10,000 fills,
- 100,000 PnL snapshots,
- daily/weekly/monthly report generation,
- multi-dimensional filtering,
- concurrent mark updates,
- report export.

Design constraints:

- reports use indexed persisted facts,
- expensive aggregates may be materialized and versioned,
- open and closed Trades remain distinguishable,
- generated reports store included IDs or immutable query manifests,
- numeric targets are benchmarked rather than invented.
