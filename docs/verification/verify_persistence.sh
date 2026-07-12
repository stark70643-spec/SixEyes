#!/usr/bin/env bash
# Phase 0.2 — data-level persistence proof (PostgreSQL, Redis, MinIO).
#
# WHY THIS EXISTS
# ---------------
# The Docker evidence returned on 2026-07-12 proves service HEALTH and that the
# named volumes are re-attached across a restart (Redis reloads its AOF, Postgres
# starts from the existing data directory). It does NOT prove DATA-LEVEL
# persistence: no marker row, key, or object was written before the restart.
# Redis logged `keys loaded: 0`, which is consistent with nothing having been set.
#
# This script writes a marker to each service, restarts the stack, and asserts the
# marker survived. Run it from the repository root with the stack up and `.env`
# present. It is idempotent and cleans up after itself.
#
# Usage:  bash docs/verification/verify_persistence.sh
# Exit 0 = all three persisted. Non-zero = a persistence failure (fail closed).

set -euo pipefail

MARKER="phase02-$(date -u +%Y%m%dT%H%M%SZ)"
BUCKET="sixeyes-persist-check"

# shellcheck disable=SC1091
set -a; source .env; set +a

echo "== 1. Writing markers (before restart) =="

echo "-- postgres: create marker table + row"
docker compose exec -T postgres psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -v ON_ERROR_STOP=1 -c \
  "CREATE TABLE IF NOT EXISTS persistence_check (id serial PRIMARY KEY, marker text NOT NULL);
   INSERT INTO persistence_check (marker) VALUES ('$MARKER');"

echo "-- redis: SET key"
docker compose exec -T redis redis-cli -a "$REDIS_PASSWORD" --no-auth-warning \
  SET persistence_check "$MARKER" > /dev/null
docker compose exec -T redis redis-cli -a "$REDIS_PASSWORD" --no-auth-warning BGREWRITEAOF > /dev/null
sleep 2

echo "-- minio: create bucket + put object"
docker compose exec -T minio sh -c "
  mc alias set local http://localhost:9000 '$MINIO_ROOT_USER' '$MINIO_ROOT_PASSWORD' >/dev/null &&
  mc mb --ignore-existing local/$BUCKET >/dev/null &&
  echo '$MARKER' > /tmp/marker.txt &&
  mc cp /tmp/marker.txt local/$BUCKET/marker.txt >/dev/null"

echo
echo "== 2. Restarting stack =="
docker compose down
docker compose up -d
echo "-- waiting for health..."
for _ in $(seq 1 60); do
  if [ "$(docker compose ps --format '{{.Health}}' | grep -c healthy)" -eq 3 ]; then break; fi
  sleep 2
done
docker compose ps

echo
echo "== 3. Asserting markers survived (after restart) =="
fail=0

pg_val=$(docker compose exec -T postgres psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -tAc \
  "SELECT marker FROM persistence_check ORDER BY id DESC LIMIT 1;" | tr -d '[:space:]')
if [ "$pg_val" = "$MARKER" ]; then echo "  PASS postgres : $pg_val"; else echo "  FAIL postgres : got '$pg_val'"; fail=1; fi

redis_val=$(docker compose exec -T redis redis-cli -a "$REDIS_PASSWORD" --no-auth-warning \
  GET persistence_check | tr -d '[:space:]')
if [ "$redis_val" = "$MARKER" ]; then echo "  PASS redis    : $redis_val"; else echo "  FAIL redis    : got '$redis_val'"; fail=1; fi

minio_val=$(docker compose exec -T minio sh -c "
  mc alias set local http://localhost:9000 '$MINIO_ROOT_USER' '$MINIO_ROOT_PASSWORD' >/dev/null &&
  mc cat local/$BUCKET/marker.txt" | tr -d '[:space:]')
if [ "$minio_val" = "$MARKER" ]; then echo "  PASS minio    : $minio_val"; else echo "  FAIL minio    : got '$minio_val'"; fail=1; fi

echo
echo "== 4. Cleanup =="
docker compose exec -T postgres psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c \
  "DROP TABLE IF EXISTS persistence_check;" > /dev/null
docker compose exec -T redis redis-cli -a "$REDIS_PASSWORD" --no-auth-warning DEL persistence_check > /dev/null
docker compose exec -T minio sh -c "
  mc alias set local http://localhost:9000 '$MINIO_ROOT_USER' '$MINIO_ROOT_PASSWORD' >/dev/null &&
  mc rb --force local/$BUCKET >/dev/null" || true

if [ "$fail" -eq 0 ]; then
  echo "RESULT: PASS — PostgreSQL, Redis, and MinIO all persisted data across restart."
  exit 0
fi
echo "RESULT: FAIL — at least one service did not persist data across restart."
exit 1
