# Partition Strategy

Market-event partitioning may use hourly partitions for high-volume data.

State, Signal, Trade, and Governance data may use daily or monthly partitions depending on volume.

Options-chain snapshots may partition by:

```text
instrument / underlying contract / expiry / trading date / hour
```

News may partition by:

```text
source / event class / publication date
```

Account and Trade records require user-scope isolation.

A partition strategy is versioned and stored in each manifest.

Partition changes create a new dataset version; old partitions remain valid for historical replay.
