# Pulse — API Analytics & Monitoring Platform

<p align="center">
  <strong>Track, analyze, and monitor your API usage in real-time</strong>
</p>

<p align="center">
  <a href="#features">Features</a> •
  <a href="#tech-stack">Tech Stack</a> •
  <a href="#quick-start">Quick Start</a> •
  <a href="#api">API</a>
</p>

---

## Overview

**Pulse** is a production-ready Django API analytics platform that gives you visibility into your API traffic. Log every request, monitor response times, track success rates, and gain insights through a clean REST API.

Built with modern Django best practices: JWT authentication, API key support, OpenAPI documentation, rate limiting, and Docker deployment.

## Features

- **JWT & API Key Authentication** — Stateless JWT tokens + API keys for scripts and automation
- **Request Logging Middleware** — Automatically captures all `/api/` requests with response times
- **Real-time Dashboard** — Today's request count, avg response time, success rate, top endpoints
- **Request History** — Filterable log of all API calls with path, method, status, latency
- **Endpoint Registry** — Register endpoints for grouping and analysis
- **OpenAPI / Swagger** — Interactive API docs at `/api/docs/`
- **Rate Limiting** — Configurable throttle rates (anon: 100/hr, user: 1000/hr)
- **Docker Ready** — PostgreSQL + Redis via Docker Compose for local development

## Tech Stack

| Component | Technology |
|-----------|------------|
| Backend | Django 5.x, Django REST Framework |
| Auth | JWT (SimpleJWT), Custom API Key auth |
| Database | PostgreSQL (prod) / SQLite (dev) |
| Cache | Redis (optional) |
| API Docs | drf-spectacular (OpenAPI 3) |
| Deployment | Gunicorn, WhiteNoise |

## Quick Start

### Local (SQLite)

```bash
# Clone and setup
git clone https://github.com/devabusayed/pulse-api-analytics.git
cd pulse-api-analytics
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env: set SECRET_KEY, DEBUG=True

# Migrate and run
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open [http://127.0.0.1:8000/api/docs/](http://127.0.0.1:8000/api/docs/) for Swagger UI.

### Docker (PostgreSQL + Redis)

```bash
cp .env.example .env
docker compose up -d
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

API: [http://localhost:8000/api/docs/](http://localhost:8000/api/docs/)

## API

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/auth/token/` | POST | Login (JWT) |
| `/api/v1/auth/token/refresh/` | POST | Refresh JWT |
| `/api/v1/auth/me/` | GET | Current user |
| `/api/v1/auth/api-keys/` | GET, POST | List / create API keys |
| `/api/v1/analytics/dashboard/` | GET | Today's stats |
| `/api/v1/analytics/requests/` | GET | Request log (filterable) |
| `/api/v1/analytics/endpoints/` | GET, POST | Endpoint registry |
| `/api/v1/analytics/usage/` | GET | Daily usage summaries |

### Example: Get JWT and call dashboard

```bash
# Login
TOKEN=$(curl -s -X POST http://localhost:8000/api/v1/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"yourpass"}' | jq -r '.access')

# Dashboard
curl -H "Authorization: Bearer $TOKEN" \
  http://localhost:8000/api/v1/analytics/dashboard/
```

## Project Structure

```
pulse-api-analytics/
├── config/           # Django settings, urls
├── apps/
│   ├── core/         # Auth, users, API keys
│   └── analytics/    # Request logging, dashboard
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## License

MIT
