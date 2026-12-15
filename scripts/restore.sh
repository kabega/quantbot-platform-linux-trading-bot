#!/usr/bin/env bash
set -Eeuo pipefail
cd "$(dirname "$0")/.."
[[ $# -eq 1 && -f "$1" ]] || { echo "Usage: $0 backups/file.sql.gz"; exit 2; }
read -r -p "This overwrites database data. Type RESTORE: " answer
[[ "$answer" == RESTORE ]] || exit 1
set -a; source .env; set +a
gunzip -c "$1" | docker compose exec -T db psql -U "$POSTGRES_USER" "$POSTGRES_DB"
echo "Restore complete"
