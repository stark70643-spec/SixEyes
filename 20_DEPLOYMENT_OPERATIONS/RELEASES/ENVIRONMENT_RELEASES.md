# Environment, Release, and Configuration Management

**Document ID:** `SIXEYES-RELEASES-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## Release package

- source commit,
- build artifact digest,
- dependency lock,
- schema migrations,
- configuration schemas,
- policy versions,
- feature flags,
- test evidence,
- security scan,
- license review,
- rollback plan,
- release approvals.

## Deployment strategy

Candidate strategies:

```text
ROLLING
BLUE_GREEN
CANARY
SHADOW
RESEARCH_ONLY
```

Critical services prefer canary/blue-green with explicit health gates.

## Configuration

- configuration is versioned,
- secrets are references,
- environment overrides are explicit,
- production changes require audit,
- unknown configuration fails validation,
- config and code compatibility is tested.

## Database changes

Use expand/migrate/contract where possible.

Rollback never erases historical domain records.
