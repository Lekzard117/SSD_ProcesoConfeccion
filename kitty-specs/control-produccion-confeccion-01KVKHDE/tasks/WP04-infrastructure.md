---
work_package_id: WP04
title: Infrastructure & Deployment
dependencies:
- WP01
- WP02
- WP03
requirement_refs:
- FR-001
tracker_refs: []
planning_base_branch: feat/control-produccion-confeccion
merge_target_branch: feat/control-produccion-confeccion
branch_strategy: Planning artifacts for this mission were generated on feat/control-produccion-confeccion. During /spec-kitty.implement this WP may branch from a dependency-specific base, but completed changes must merge back into feat/control-produccion-confeccion unless the human explicitly redirects the landing branch.
subtasks:
- T014
- T015
- T018
- T024
- T025
agent: "opencode"
history: []
agent_profile: implementer-ivan
authoritative_surface: src/backend/
create_intent:
- src/backend/migrations/
- src/backend/app.py
- src/backend/config.py
- src/backend/requirements.txt
- frontend/package.json
- frontend/vite.config.ts
execution_mode: code_change
model: claude-sonnet-4
owned_files:
- src/backend/migrations/
- src/backend/app.py
- src/backend/config.py
- src/backend/requirements.txt
- frontend/package.json
- frontend/vite.config.ts
role: implementer
tags: []
shell_pid: "76438"
---

## ⚡ Do This First: Load Agent Profile
> /ad-hoc-profile-load --profile implementer

## Objective
Flask app factory, migrations, Vite scaffold, logging, optional Docker.

## Context
Foundation for running locally: Alembic, Flask, CORS, Vite proxy, Docker Compose.

## Detailed Subtask Guidance

### T014 – PostgreSQL Migration Scripts
`src/backend/migrations/`: alembic init, auto-generate migration.

### T015 – Flask Application Factory
`src/backend/app.py`: create_app(), init db/migrate/jwt/cors, register blueprints, health endpoint.

### T018 – Vite Frontend Scaffold
`frontend/`: React+TS Vite, proxy /api→localhost:5000, build to backend/static/.

### T024 – Simple Logging
`src/backend/app.py`: Python logging, JSON formatter, request duration.

### T025 – Dockerize Application (Optional)
Dockerfile, docker-compose.yml with Postgres, Flask, nginx.

## Definition of Done
- [ ] Migrations apply on fresh DB
- [ ] Flask starts with blueprints
- [ ] Vite dev server starts and proxies API
- [ ] Logging configured
- [ ] Docker Compose runs full stack (optional)

## Activity Log

- 2026-06-21T06:07:14Z – opencode – shell_pid=76438 – Assigned agent via action command
- 2026-06-21T06:08:48Z – opencode – shell_pid=76438 – Ready for review: migrations, Vite scaffold, logging, Docker. 27 tests pass.
- 2026-06-21T06:08:57Z – opencode – shell_pid=76438 – Started review via action command
- 2026-06-21T06:09:27Z – user – shell_pid=76438 – Review passed: migrations scaffold, Vite proxy, JSON logging, Docker Compose. 27 tests pass.
