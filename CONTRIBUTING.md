# Contributing to SixEyes v3

The Frozen RC1 architecture is the highest authority. Read it before changing code.

## Before you start

1. Read the current freeze and `00_MASTER/MASTER_ARCHITECTURE_INDEX.md`.
2. Build only the approved milestone (`IMPLEMENTATION_ORDER.md`).
3. Consult `MILESTONE_0_CHECKLIST.md` (or the active milestone checklist) and
   `BUILD_LOG.md`.

## Non-negotiable rules

1. Do not add automatic trade execution or order routing. There is no
   order-routing capability anywhere in this system.
2. Do not restore the superseded cyan/blue theme or collapse the Signal lifecycle.
3. Do not hard-code providers, models, credentials, formulas, or account rules.
4. Do not import a provider SDK inside `app/domain/**`. Domain code requests
   capabilities, never vendor names.
5. The frontend never touches a database or a credential.
6. Configuration stores secret **references**, never secret values. No secret in
   source, logs, events, exports, or AI prompts.
7. Money is fixed-precision `Decimal` with a currency. Timestamps are timezone-aware
   UTC. No `dict[str, Any]` for primary domain meaning.
8. Add tests for every state transition and every hard rule.

## Workflow

- Trunk-based; short-lived branches; small PRs.
- Every PR references the checklist task or gap it advances, and updates the
  checklist status when a task moves to Completed.
- Every significant decision gets an ADR in `docs/adr/`.
- Run `make lint type test` locally before pushing; CI runs the same gate and
  **fails closed** on any boundary, secret, or type violation.

## Definition of Done (per `CLAUDE_DEFINITION_OF_DONE`)

A task is Completed only when production behavior is implemented, ownership is
clear, schema/API are versioned, persistence and migrations exist where relevant,
idempotency and authorization are enforced where relevant, audit and observability
exist where relevant, unit + integration tests pass, failure modes are tested,
rollback exists where relevant, and docs + checklist + `BUILD_LOG.md` are updated.
A mock, a passing unit test alone, or a document update alone is **not** completion.

## Found an architecture problem?

Stop. Open an **Architecture Change Request (ACR)** (proposal, impact, affected
contracts, migration, tests, rollback, approval request) per
`PROJECT_CONSTITUTION §16`. Never edit the frozen architecture silently.
