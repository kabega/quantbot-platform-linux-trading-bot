# QuantBot Platform
Dockerized crypto research and paper-trading starter: Django REST, React/Vite, PostgreSQL, Redis/Celery, CCXT public market data, Nginx, Prometheus and Grafana.

## Safety
Paper trading is the default and only supported execution mode. Orders only change the local simulated portfolio; no exchange order-placement methods or live execution are included. This software does not promise returns. Crypto trading is high risk.

## Linux quick start
Requirements: Linux, Docker Engine, Docker Compose plugin, curl and openssl.
```bash
unzip quantbot-platform-linux.zip
cd quantbot-platform
cp .env.example .env
# Change all placeholder passwords and SECRET_KEY before public exposure.
chmod +x scripts/*.sh
./scripts/install.sh
```
Dashboard: http://localhost · API health: http://localhost/api/health/ · Admin: http://localhost/admin/ · Grafana: http://localhost/grafana/

Create administrator: `docker compose exec backend python manage.py createsuperuser`

## API
- GET `/api/health/`
- GET `/api/market/ticker/?symbol=BTC/USDT&exchange=binance`
- GET `/api/portfolio/`
- GET `/api/orders/`
- POST `/api/orders/create/` JSON: `{"symbol":"BTC/USDT","side":"buy","quantity":"0.001","price":"60000"}`
- GET/POST `/api/strategies/`

Paper orders are simulated limit fills at the supplied price, with a 0.1% fee. Strategies are stored configurations; automatic strategy order execution is intentionally not enabled in this starter.

## Operations
`docker compose ps`, `docker compose logs -f backend celery_worker`, `./scripts/backup.sh`, `./scripts/restore.sh backups/your-backup.sql.gz`

## Before internet exposure
Set strong unique secrets, narrow `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`, configure HTTPS, restrict Grafana, firewall ports, secure SSH, keep database/Redis private, and test encrypted off-site backups. Review security, dependencies, exchange terms and applicable laws independently.
