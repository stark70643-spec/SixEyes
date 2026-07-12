# Trade Data Boundary Test Requirements

Required future tests:

- Trade APIs enforce user and Account ownership,
- full external Account numbers never appear,
- credentials never appear in Trade or fill payloads,
- journal exports require authorization,
- attachment references are access-controlled,
- support bundles redact private notes by default,
- correction actions require authenticated identity,
- audit events contain references rather than secret payloads.
