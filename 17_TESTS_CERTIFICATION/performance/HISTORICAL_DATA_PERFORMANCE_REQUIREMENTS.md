# Historical Data Performance Requirements

Benchmark:

- sustained live NQ/GC tick capture,
- depth capture,
- options snapshots,
- News bursts,
- 1,000 open partitions across sources,
- daily validation,
- compaction,
- dataset catalog queries,
- replay bundle creation,
- accelerated replay,
- cold archive retrieval.

Measure:

- capture lag,
- queue depth,
- partition-seal latency,
- checksum throughput,
- validation throughput,
- compaction throughput,
- replay throughput,
- storage growth.

Numeric targets must be benchmarked and approved rather than invented.
