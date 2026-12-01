# CivicPing

A neighborhood issue reporting and tracking platform. Residents report local infrastructure problems (potholes, broken streetlights, water leaks, noise), upvote existing issues, and follow resolution progress on a map. Moderators triage, assign, and resolve issues. Admins manage areas, categories, and users.

> **Status:** early development. The project is being built from scratch in stages, so the features below describe the target, not what runs today.

## Problem

Residents call municipal helplines that go nowhere, post on social media with no follow-up, or live with the problem. Local bodies have no structured intake, no prioritization, and no visibility into what is broken in their ward. CivicPing aims to give both sides a simple, transparent system.

## Planned features

- **Issue map and feed**: all reported issues on a Leaflet map, filterable by category and status, with "nearby" search backed by PostGIS.
- **Authentication and roles**: Google sign-in or email/password, with Resident, Moderator, and Admin roles.
- **Issue workflow**: report with photo and location, upvote, comment, change status, assign, with a full status history.
- **Background jobs**: image thumbnails, daily email digests per area, and reminders for issues open more than 7 days.
- **Reports**: Excel export of issues filtered by area, category, date range, and status.
- **Live updates and observability**: real-time map updates, structured logging, health and metrics endpoints, and distributed tracing.

## Tech stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3.12 |
| Framework | Flask 3.x |
| Database | PostgreSQL 16 + PostGIS |
| ORM / migrations | SQLAlchemy 2.0, GeoAlchemy2, Alembic |
| Auth | Flask-JWT-Extended (httpOnly cookies + CSRF), Authlib (Google OAuth2) |
| Queue / cache | Celery 5 + Redis |
| Real-time | Flask-SocketIO |
| Observability | structlog, prometheus_client, OpenTelemetry |
| Testing | pytest, pytest-cov, factory_boy |
| Containers / CI | Docker, docker-compose, GitHub Actions |
| Frontend | React 19, Vite, TypeScript, TanStack Query, Tailwind CSS, shadcn/ui, react-leaflet |

## Planned project structure

```
civicping/
├── docker-compose.yml
├── Dockerfile
├── .github/workflows/ci.yml
├── server/
│   ├── app/
│   │   ├── __init__.py        # create_app() factory
│   │   ├── config.py
│   │   ├── extensions.py
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── api/               # blueprints per domain, under /api/v1
│   │   ├── services/          # business logic
│   │   ├── tasks/             # Celery tasks
│   │   ├── middleware/
│   │   └── utils/
│   ├── migrations/
│   └── tests/
└── client/                    # React + Vite + TypeScript app
```

## Data model (core tables)

`users`, `categories`, `areas`, `issues`, `upvotes`, `comments`, and `issue_status_history`. Issues store their location as a PostGIS `geography(Point, 4326)`.

## Getting started

Setup instructions will be added as the project becomes runnable. The intended local workflow is:

```bash
git clone https://github.com/Bhavit720/CivicPing.git
cd CivicPing
docker-compose up -d postgres redis
```

then run the Flask API from `server/` and the React app from `client/`.

## Configuration

Settings come from environment variables. A `.env.example` file listing every variable will be provided; copy it to `.env` and fill in your own values. Never commit real secrets.

## Testing

```bash
cd server
pytest --cov=app
```

## License

See [LICENSE](LICENSE).
