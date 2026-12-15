#!/usr/bin/env bash
set -Eeuo pipefail
cd "$(dirname "$0")/.."
command -v docker >/dev/null || { echo "Install Docker Engine first."; exit 1; }
docker compose version >/dev/null
if [[ ! -f .env ]]; then
  cp .env.example .env
  SECRET=$(openssl rand -hex 32); DBPASS=$(openssl rand -hex 24); REDISPASS=$(openssl rand -hex 24); GRAFANAPASS=$(openssl rand -hex 16)
  sed -i "s|replace-with-a-long-random-secret|$SECRET|; s|replace-with-a-strong-database-password|$DBPASS|g; s|replace-with-a-strong-redis-password|$REDISPASS|; s|replace-with-a-strong-grafana-password|$GRAFANAPASS|" .env
fi
chmod 600 .env
docker compose config >/dev/null
docker compose up -d --build
for i in {1..40}; do
  if curl -fsS http://localhost/api/health/ >/dev/null; then echo "QuantBot is running at http://localhost"; exit 0; fi
  sleep 3
done
echo "Check startup with: docker compose logs backend"; exit 1
