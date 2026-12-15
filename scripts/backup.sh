#!/usr/bin/env bash
set -Eeuo pipefail
cd "$(dirname "$0")/.."; mkdir -p backups
set -a; source .env; set +a
OUT="backups/quantbot_$(date -u +%Y%m%d_%H%M%S).sql.gz"
docker compose exec -T db pg_dump -U "$POSTGRES_USER" "$POSTGRES_DB" | gzip > "$OUT"
echo "Created $OUT"
