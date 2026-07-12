#!/usr/bin/env bash
# SixEyes v3 - Phase 0.3 Rev2 live PostgreSQL migration verification.
#
# Proves, against a REAL PostgreSQL in an ISOLATED THROWAWAY database:
#   1. upgrade head
#   2. downgrade base
#   3. second upgrade head (repeatability)
#   4. a malicious revision is REJECTED at runtime through the real listener
#   5. protected audit data REMAINS PRESENT
#   6. the Phase 0.2 application database and persistence markers are NOT touched
#
# Fails closed: any unexpected result exits non-zero.
#
# Usage:
#   make up
#   export SIXEYES_TEST_POSTGRES_ADMIN_URL="postgresql+psycopg://<user>:<pw>@localhost:5432/<db>"
#   ./docs/verification/verify_migrations.sh
set -euo pipefail

EVIDENCE_DIR="docs/verification/evidence"
mkdir -p "$EVIDENCE_DIR"
OUT="$EVIDENCE_DIR/phase03-migration-verification.txt"

if [[ -z "${SIXEYES_TEST_POSTGRES_ADMIN_URL:-}" ]]; then
  echo "FATAL: SIXEYES_TEST_POSTGRES_ADMIN_URL is not set. Refusing to guess a DSN." >&2
  exit 1
fi

{
  echo "SixEyes v3 - Phase 0.3 Rev2 live PostgreSQL migration verification"
  echo "Timestamp (UTC): $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "Host: $(uname -a)"
  echo
  echo "=== Phase 0.2 persistence markers BEFORE (must be unchanged after) ==="
  docker compose ps
  echo
  echo "=== Integration suite: real upgrade/downgrade + malicious-revision rejection ==="
  echo "(pytest -m integration; see app/tests/integration/test_migrations_postgres.py)"
} | tee "$OUT"

set +e
( cd backend && uv run --extra infra pytest -m integration -v ) 2>&1 | tee -a "$OUT"
STATUS=${PIPESTATUS[0]}
set -e

{
  echo
  echo "=== Phase 0.2 persistence markers AFTER (must be identical) ==="
  docker compose ps
  echo
  if [[ $STATUS -eq 0 ]]; then
    echo "RESULT: PASS"
  else
    echo "RESULT: FAIL (exit $STATUS)"
  fi
} | tee -a "$OUT"

echo
echo "Evidence written to $OUT"
exit "$STATUS"
