# Historical Data Management

The canonical structure is:

```text
Historical Data Management
├── Historical Data Manager
└── Historical Data Creator
```

The Manager imports, catalogs, validates, repairs, compacts, retains, and serves datasets.

The Creator continuously captures live SixEyes data so the project can build its own historical archive over time.

All datasets preserve raw, normalized, validated, derived, compiled, and replay layers separately.
