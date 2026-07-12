# News Latency and Throughput Performance Requirements

Benchmark:

- scheduled-release bursts,
- breaking-news bursts,
- 100 source adapters,
- duplicate-heavy syndication,
- simultaneous NQ/GC relevance,
- cluster updates,
- source-health degradation,
- Signal expiry fan-out,
- historical replay.

Measure:

- source publication to receive latency,
- receive to normalization latency,
- normalization to cluster latency,
- cluster to risk latency,
- risk to Signal update latency,
- duplicate suppression ratio,
- false-merge review rate.

Numeric service-level targets must be benchmarked and approved rather than invented.
