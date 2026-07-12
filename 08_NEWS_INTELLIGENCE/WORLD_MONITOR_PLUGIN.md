# World Monitor Plugin Contract

**Document ID:** `SIXEYES-NEWS-WORLDMONITOR-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Role

World Monitor is an optional OSINT and global-intelligence adapter that may supply:

- aggregated news,
- geopolitical context,
- conflict and military events,
- infrastructure events,
- cyber events,
- disaster events,
- commodity and finance context,
- original-source references where available.

It is not the sole News source.

## 2. Integration principle

SixEyes integrates through a provider-neutral adapter.

It must not depend on World Monitor frontend internals.

Permitted implementation modes may include:

```text
SELF_HOSTED_ADAPTER
APPROVED_API_ADAPTER
APPROVED_FEED_ADAPTER
EXPORT_IMPORT_ADAPTER
DISABLED
```

The actual mode depends on verified technical interface, license, deployment, and storage rights.

## 3. Candidate repository review

The currently evaluated candidate repository is the open-source World Monitor project associated with the `koala73/worldmonitor` GitHub repository.

Before implementation, SixEyes must re-verify:

- canonical repository ownership,
- current release,
- license and obligations,
- available APIs or feeds,
- self-hosting requirements,
- security posture,
- data-source terms,
- redistribution and storage rights.

No architecture decision assumes a stable public API.

## 4. Adapter input

Provider-native payloads remain outside the News domain.

The adapter maps them to:

```text
RawNewsItem
SourceHealthSnapshot
ProviderEventReference
OriginalSourceReference
```

## 5. Required provenance

For each item:

- World Monitor item ID where available,
- original publisher,
- original URL or identifier,
- World Monitor first-seen time,
- original publication time,
- update time,
- category,
- geography,
- source chain,
- raw-content storage permission,
- adapter version.

## 6. Confidence rule

World Monitor is classified as an aggregator/OSINT platform unless a field is explicitly original.

Critical factual claims should be corroborated by:

- original source,
- official source,
- or independent high-authority sources.

## 7. Deduplication

World Monitor items are deduplicated against all other sources.

The World Monitor copy and original publisher copy remain separate source records inside one event cluster.

## 8. Health

Capabilities are monitored independently:

```text
GLOBAL_NEWS
GEOPOLITICAL
INFRASTRUCTURE
CYBER
DISASTER
COMMODITIES
ORIGINAL_SOURCE_LINKS
```

Partial capability failure creates a degraded state.

## 9. Security

- credentials remain in Credential Vault,
- remote content is untrusted,
- HTML is sanitized,
- redirects are validated,
- file attachments are blocked or sandboxed,
- prompt injection in source content is treated as hostile text,
- plugin output cannot issue runtime commands.

## 10. AI summaries

Any AI-generated World Monitor summary is labeled `MODEL_OUTPUT`.

It is not the source of truth.

## 11. Fallback

If World Monitor fails:

- official and other approved sources continue,
- risk does not become NONE,
- capability health is shown,
- Signals dependent on the missing capability follow degraded-mode policy.
