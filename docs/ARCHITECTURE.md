# Architecture

## Root Folders

- `backend/`: Django REST API, business logic, database models, ML services, scraping services, and integrations.
- `frontend/`: React client application with routing, reusable UI components, API clients, and pages.
- `docs/`: Architecture notes, module plan, API contracts, and deployment documentation.
- `scripts/`: Utility scripts for development, maintenance, and deployment.
- `docker-compose.yml`: Local infrastructure, starting with MySQL.
- `.env.example`: Required environment variables without secrets.

## Backend Architecture

The Django backend is organized around feature apps under `backend/apps/`.

Planned apps:

- `accounts`: user registration, login, JWT, and profile APIs.
- `resumes`: resume uploads, parsed resume data, extraction services.
- `jobs`: job listings, scraping, salary and skill demand data.
- `matching`: resume-to-job matching and missing-skill logic.
- `predictions`: employability, role prediction, and salary recommendation.
- `recommendations`: YouTube, GitHub, and learning-resource recommendations.
- `analytics`: dashboard aggregates and trend endpoints.

Shared behavior should live in explicit services inside the owning app instead of growing large views or serializers.

## Frontend Architecture

The React app is organized by responsibility:

- `src/api/`: Axios client and API wrappers.
- `src/components/`: reusable UI components.
- `src/layouts/`: shared page layouts.
- `src/pages/`: route-level screens.
- `src/routes/`: route definitions and protected-route helpers.

Pages should call API wrapper functions, not Axios directly. Components should stay reusable and receive data through props.

## API Style

All backend APIs are versioned under:

```text
/api/v1/
```

Authentication will use JWT access and refresh tokens.

## Production Notes

Production settings will disable debug mode, require explicit allowed hosts, use secure cookies when applicable, and read secrets from environment variables. Background jobs and scheduled scraping can later be handled by Celery or a platform scheduler.

