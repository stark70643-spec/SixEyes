# SixEyes Claude Code Instructions

## Authority

The SixEyes v3 Frozen Architecture RC1 is the highest authority.

Read these first:

1. 22_CLAUDE_HANDOFF/CLAUDE_START_HERE_FROZEN_RC1.md
2. 00_MASTER/FINAL_RELEASE/FINAL_FREEZE_CERTIFICATE.md
3. 00_MASTER/PROJECT_CONSTITUTION.md
4. 22_CLAUDE_HANDOFF/CLAUDE_BUILD_HANDOFF.md
5. 22_CLAUDE_HANDOFF/IMPLEMENTATION_ORDER.md
6. MILESTONE_0_CHECKLIST.md
7. BUILD_LOG.md

Do not redesign the frozen architecture silently.

When implementation requires an architecture change, stop and raise a formal
Architecture Change Request.

## Constitutional boundaries

Signal != Trade
Suggested position != Confirmed position
No order routing
No automated execution
No automatic trade closing
No automatic strategy promotion
AI model != God Engine
Recommendation != production change
Architecture complete != production complete

## Current work

Accepted baseline remains Phase 0.3 Rev4 (accepted; tag phase-0.3-rev4-accepted, commit 03dfe45).

Phase 0.3 files, evidence, and artifacts are accepted and must not be rewritten.

Phase 0.4 (test harness and architecture guards) is delivered PARTIAL/BLOCKED: 0.4.4
(contract/JSON-Schema parity) is unresolved and remains [~]. Its typed-contract unblock
belongs to Milestone 2 or later and is not authorized during Phase 0.5. Phase 0.4 is NOT
accepted; no Phase 0.4 acceptance tag exists or may be created.

Work only on Phase 0.5 (CI/CD pipeline and docs validation).

Beginning Phase 0.5 does NOT constitute Phase 0.4 acceptance and does not close 0.4.4.

Do not begin Milestone 1.

## Repository safety

- Never read, display, copy, log, or commit .env values.
- Never commit secrets.
- Never delete accepted files.
- Never use git reset --hard without explicit user approval.
- Never use docker compose down -v without explicit user approval.
- Preserve backend/uv.lock unless dependencies legitimately change.
- Do not fabricate test, Docker, migration, or verification results.

## Development process

Before editing:

1. Read the relevant Frozen RC1 documents.
2. Read MILESTONE_0_CHECKLIST.md.
3. Read BUILD_LOG.md.
4. Inspect git status and git diff.
5. Present a detailed plan.

During implementation:

- Work one phase only.
- Add executable tests for every fix.
- Run the real quality gates.
- Run PostgreSQL integration tests against an isolated throwaway database.
- Keep Phase 0.2 data and volumes untouched.
- Update BUILD_LOG.md after each completed task.
- Update MILESTONE_0_CHECKLIST.md honestly.

Before completion:

- Run all quality gates.
- Record actual evidence.
- Regenerate TREE.txt.
- Regenerate FILE_MANIFEST.json.
- Confirm .env, .git, .venv, caches, and secrets are excluded from artifacts.
- Stop before Milestone 1.
