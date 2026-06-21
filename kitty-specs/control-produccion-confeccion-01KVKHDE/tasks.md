# Work Package Index

## Subtask Index

| T# | Description | WP | Parallel? |
|----|-------------|----|----------|
| T001 | Configure Identity Workflow | WP01 | [P] |
| T002 | Set up Keycloak Auth Layer | WP01 | [P] |
| T003 | Implement User Registration API | WP01 | [P] |
| T004 | Implement User Session Management | WP01 | [P] |
| T005 | Implement Rate Limiting Middleware | WP01 | [P] |
| T006 | Design Order CRUD Schema | WP02 | [P] |
| T007 | Define Garment Model & Relationships | WP02 | [P] |
| T008 | Implement Order Creation API | WP02 | [P] |
| T009 | Implement Garment Type & Talla APIs | WP02 | [P] |
| T010 | Design Production Event Schema | WP03 | [P] |
| T011 | Implement Corte Event Handling | WP03 | [P] |
| T012 | Implement Costura Event Handling | WP03 | [P] |
| T013 | Add Balance Calculation Logic | WP03 | [P] |
| T014 | Build PostgreSQL Migration Scripts | WP04 | [D] |
| T015 | Set up Flask Application Factory | WP04 | [D] |
| T016 | Configure Flask-JWT-Extended for JWT Auth | WP01 | [P] |
| T017 | Design REST API Contracts | WP01 | [P] |
| T018 | Build Vite Frontend Scaffold | WP04 | [D] |
| T019 | Implement Auth Context in React | WP01 | [P] |
| T020 | Implement Rate Limit UI Feedback | WP01 | [P] |
| T021 | Create Dashboard for Order Progress | WP02 | [P] |
| T022 | Add Statistics Visualization | WP03 | [P] |
| T023 | Optimize Query Performance | WP03 | [P] |
| T024 | Add Simple Logging | WP04 | [D] |
| T025 | Dockerize Application (Optional) | WP04 | [D] |

## Work Packages

## WP01 — Identity & Access Management
- **Depends on**: None
- **Includes subtasks**: T001, T002, T003, T004, T016, T017, T019, T020
- **Goal**: Secure login/registration with role‑based access control using JWT stateless auth.
- **Test Criteria**: Successful login/logout, role restriction enforcement, rate‑limit behavior.
- **Implementation Sketch**:
  - Configure JWT secret via env variable.
  - Add `POST /api/auth/login` and `POST /api/auth/register` endpoints.
  - Add `POST /api/auth/logout` and `POST /api/auth/logout_all`.
  - Add rate‑limiting middleware (5 attempts / 15 min per IP).
  - Front‑end `AuthContext` with login/logout functions and role‑aware route guards.
  - Add operational unit tests (rate‑limit, invalid credentials, expired token).
- **Ownership**: `owned_files` → `["src/backend/api/auth.py","src/frontend/src/contexts/AuthContext.tsx","src/models/user.py","tests/api/test_auth.py"]`
- **Execution Style**: Sequential with parallelizable subtasks marked `[P]`

## WP02 — Order & Garment Management
- **Depends on**: WP01
- **Includes subtasks**: T005, T006, T007, T008, T009, T021
- **Goal**: Full CRUD for orders and garment configuration (prendas, tallas, componentes).
- **Test Criteria**: Successful order creation, validation of component‑talla‑quantity relationships, UI reflects pending components.
- **Implementation Sketch**:
  - Define `DetalleOrden` and `TipoPrenda` models.
  - Build `POST /api/orders` and `POST /api/garments` endpoints.
  - Add admin UI dresses for creating orders and selecting tallas.
  - Implement validation that a garment's component list matches required components.
- **Ownership**: `owned_files` → `["src/backend/api/orders.py","src/models/orden.py","src/models/garment.py","frontend/src/pages/orders/"]`
- **Execution Style**: Sequential; subtasks parallelizable optionally.

## WP03 — Production Ledger & Saldo
- **Depends on**: WP02
- **Includes subtasks**: T010, T011, T012, T013, T022, T023
- **Goal**: Record production events and automatically calculate saldo pendiente per prenda y talla.
- **Test Criteria**: Balance updates reflect latest cut/costura events, saldo never negative.
- **Implementation Sketch**:
  - Define `RegistroProduccion` model with `tipo_registro` (CORTE/COSTURA).
  - Implement `POST /api/production/corte` and `POST /api/production/costura`.
  - Auto‑update `Saldo` entity; enforce atomic transactions.
  - Add visualization dashboard showing pending quantities.
  - Add performance optimization for aggregate saldo queries.
- **Ownership**: `owned_files` → `["src/backend/api/production.py","src/models/produccion.py","frontend/src/pages/production/"]`
- **Execution Style**: Sequential, with optional parallelization for reporting subtasks.

## WP04 — Infrastructure & Deployment
- **Depends on**: WP01, WP02, WP03
- **Includes subtasks**: T014, T015, T018, T024, T025
- **Goal**: Establish stable dev environment, migrations, and optional Dockerized deployment.
- **Test Criteria**: Database schema migrations apply cleanly, Flask dev server runs, Vite dev server hot‑reloads, Docker image builds successfully.
- **Implementation Sketch**:
  - Run Alembic migrations (`alembic upgrade head`).
  - Add Flask `app.py` factory and `protect` routes with JWT.
  - Scaffold Vite project, integrate with Flask static serving.
  - Add logging middleware and optional Dockerfile.
- **Ownership**: `owned_files` → `["src/backend/migrations/","src/backend/app.py","frontend/docker-compose.yml","frontend/.env"]`
- **Execution Style**: Parallelizable subtasks marked with `[P]`

---

## Work Package Prompt Files

All prompt files will be located in:
```
kitty-specs/control-produccion-confeccion-01KVKHDE/tasks/
```

Each prompt file:
- Named: `WPxx-<slug>.md` (e.g., `WP01-auth-setup.md`)
- Contains YAML frontmatter with ownership and dependency info
- Includes `## ⚡ Do This First: Load Agent Profile` section
- Has detailed subtask guidance, test strategy, risks

## Implementation Concern Map Reference

- **IC-01**: Identity and Access Management (WP01)
- **IC-02**: Core Domain Configuration (WP02)
- **IC-03**: Production Execution & Ledger (WP03)
- **IC-04**: Local Infrastructure & Environment (WP04)