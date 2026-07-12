# Claude Implementation Rules

1. Read the master Constitution, terminology, freeze registry, stage records, and acceptance matrices before coding.
2. Do not modify a frozen contract without a versioned proposal.
3. Prefer typed contracts and deterministic pure functions for critical calculations.
4. Use provider-neutral capability interfaces.
5. Never place secrets in source, logs, prompts, fixtures, exports, or ZIPs.
6. Implement idempotency, correlation IDs, outbox/inbox, audit, and health from the beginning.
7. Do not implement order routing.
8. Do not claim a live adapter works until validated with real approved credentials and rights.
9. Preserve failed research, corrections, expired Signals, and historical versions.
10. Run unit, integration, replay, security, and acceptance tests for each milestone.
11. When requirements conflict, fail closed and report the conflict.
12. Never replace missing information with invented defaults.
