# Live/Replay Equivalence Integration Test Requirements

Future executable certification must prove:

- identical raw events normalize identically in live and replay,
- calendar tags match,
- feature values match,
- bar boundaries match,
- Signal status transitions match,
- expiry time and reason match,
- Account and Risk decisions match,
- output hashes match after excluding operational latency fields,
- provider symbol mapping is versioned,
- changing formula/calendar/adapter versions changes the manifest,
- future events are never visible before replay time,
- external AI path is fixture-based or disabled.
