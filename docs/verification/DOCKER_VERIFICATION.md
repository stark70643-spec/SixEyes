# Phase 0.2 — Docker Live Verification (procedure + evidence template)

**Status:** `COMPLETE — VERIFIED 2026-07-12` (health **and** data-level persistence).

Real evidence was captured in the user environment and is stored under
`docs/verification/evidence/`. Summary:

| Check | Result | Evidence |
|---|---|---|
| `docker compose config` / `pull` / `up -d` | PASS | stack started on pinned images |
| PostgreSQL healthy | **PASS** `Up (healthy)` | `phase02-compose-ps-before-restart.txt` |
| Redis healthy | **PASS** `Up (healthy)` | `phase02-compose-ps-before-restart.txt` |
| MinIO healthy | **PASS** `Up (healthy)` | `phase02-compose-ps-before-restart.txt` |
| MinIO healthcheck branch | **`curl`** — confirmed present in the pinned image | healthcheck passes |
| Logs reviewed | PASS — no fatal errors | `phase02-service-logs*.txt` |
| Restart: all 3 healthy again | **PASS** | `phase02-compose-ps-after-restart.txt` |
| Volumes re-attached on restart | PASS — Redis reloads AOF; Postgres starts from existing data dir | `phase02-service-logs-after-restart.txt` |
| **Data-level persistence** (marker survives restart) | **PASS** — postgres / redis / minio all PASS, exit 0 | `phase02-persistence-proof.txt` |

### Data-level persistence — CLOSED

An earlier round found that volume *re-attachment* was shown but data survival was
never exercised (Redis logged `keys loaded: 0`). That gap is now closed.

`docs/verification/verify_persistence.sh` was executed in the user environment. It
writes a unique marker to each service, restarts the stack, asserts each marker
survived, cleans up, and fails closed:

```text
PASS postgres
PASS redis
PASS minio
RESULT: PASS
Exit status: 0
```

Evidence: `docs/verification/evidence/phase02-persistence-proof.txt`.
**Phase 0.2 Docker live verification is complete.** Re-run the script after any
change to `docker-compose.yml` volumes or persistence settings.

## Preconditions

1. `cp .env.example .env`
2. In `.env`, replace **every** `CHANGE_ME_local_dev_only` value with a strong,
   local-only value (`POSTGRES_PASSWORD`, `REDIS_PASSWORD`, `MINIO_ROOT_PASSWORD`).
3. Never commit `.env` (it is git-ignored).

## Steps

```bash
docker compose config                         # 4) validate merged config
docker compose pull                           # 5) pull pinned images (verifies tags/digests)
docker compose up -d                           # 6) start services
# 7) wait for all three to become healthy
docker compose ps                              # 8) show status (expect healthy x3)
docker compose logs --no-color postgres redis minio   # 10) review logs
docker compose down && docker compose up -d    # 11) restart; verify volume persistence
```

Persistence check (step 11): create a value before restart and confirm it survives.

```bash
# Postgres: create a marker table, restart, confirm it still exists.
# Redis:    SET a key, restart, GET it back (appendonly is enabled).
# MinIO:    mc alias + mb a bucket (or upload an object), restart, confirm present.
```

## MinIO healthcheck decision tree

The compose file uses `curl -f http://localhost:9000/minio/health/live`. If the
pinned image does **not** contain `curl`, the container will report `unhealthy`
even though MinIO is up. Correct it based on what is actually in the image:

1. Inspect available tools:
   `docker compose exec minio sh -c 'command -v curl mc wget || echo none'`
2. If `curl` present → keep the current healthcheck.
3. Else if `mc` present → first set an alias in the healthcheck, e.g.
   `["CMD-SHELL", "mc alias set local http://localhost:9000 \"$MINIO_ROOT_USER\" \"$MINIO_ROOT_PASSWORD\" >/dev/null 2>&1 && mc ready local"]`.
4. Else if `wget` present →
   `["CMD", "wget", "-q", "--spider", "http://localhost:9000/minio/health/live"]`.
5. Else (no HTTP client in image) → remove the container healthcheck and verify
   liveness from the host: `curl -f http://localhost:9000/minio/health/live`, and
   treat MinIO readiness as the host probe passing.

Record which branch applied.

## Evidence template (paste real output)

```text
docker compose config      : PASS / FAIL  (notes)
docker compose pull        : PASS / FAIL  (resolved digests)
docker compose up -d       : PASS / FAIL
docker compose ps          :
  postgres  -> Up (healthy)   ___
  redis     -> Up (healthy)   ___
  minio     -> Up (healthy)   ___
MinIO healthcheck branch   : curl | mc | wget | host-probe
logs review                : no fatal errors? PASS / FAIL
restart + volume persist   : postgres ___  redis ___  minio ___
Docker version             : ___
Date / operator            : ___
```

Once completed, attach this filled-in file (or its content) and Phase 0.2 live
verification is closed.
