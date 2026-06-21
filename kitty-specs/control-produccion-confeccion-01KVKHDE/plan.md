# Implementation Plan: Sistema de Control de Producción

**Branch**: `feat/control-produccion-confeccion` | **Date**: 2026-06-20 | **Spec**: kitty-specs/control-produccion-confeccion-01KVKHDE/spec.md
**Input**: Feature specification from `/kitty-specs/control-produccion-confeccion-01KVKHDE/spec.md`

## Summary

MVP de sistema web para control de producción en talleres de confección. Arquitectura cliente-servidor con React SPA (frontend) y Flask REST API (backend), autenticación JWT stateless, base de datos PostgreSQL con SQLAlchemy + Alembic. Tres módulos principales: Autenticación, Prendas/Órdenes, Componentes/Producción. Despliegue local en servidor del taller.

## Technical Context

**Language/Version**: Python 3.11, Node.js 20 (React 18)
**Primary Dependencies**: Flask 3.x, Flask-JWT-Extended, SQLAlchemy 2.x, Alembic, React 18, Vite, Axios, React Router
**Storage**: PostgreSQL 15+ (relacional)
**Testing**: Pytest (backend), Vitest + React Testing Library (frontend). Sin meta de cobertura mínima definida.
**Target Platform**: Linux server (Ubuntu 22.04+), navegadores web modernos
**Project Type**: Web application (backend + frontend)
**Performance Goals**: Respuesta API < 1 segundo para operaciones CRUD; carga inicial frontend < 3 segundos
**Constraints**: Despliegue local sin contenedores; memoria < 512MB servidor; sin type checking obligatorio
**Scale/Scope**: ~10-50 usuarios concurrentes; 3 módulos principales; ~15 endpoints REST; ~8 entidades de dominio

## Charter Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Charter Policy | Compliance | Notes |
|---|---|---|
| Testing: Pytest backend | ✅ Pass | Pytest configurado en Technical Context |
| Quality Gates: Funcionalidad correcta | ✅ Pass | Sin linter/type checking requerido para MVP |
| Review Policy: Revisión funcional antes de merge | ✅ Pass | Proceso de review documentado |
| Performance: Sin requisitos definidos | ✅ Pass | Goals realistas agregados (no contractuales) |
| Deployment: Servidor local, PostgreSQL | ✅ Pass | Arquitectura alineada |
| Available Tools: spec-kitty, git, pytest | ✅ Pass | Herramientas disponibles |

**Charter Check: PASS** — Sin violaciones. Proceder a Phase 0.

## Project Structure

### Documentation (this mission)

```
kitty-specs/control-produccion-confeccion-01KVKHDE/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output (/spec-kitty.tasks)
```

### Source Code (repository root)

```
backend/
├── src/
│   ├── app.py                 # Factory de aplicación Flask
│   ├── config.py              # Configuración por entorno
│   ├── extensions.py          # Inicialización de extensiones (db, jwt, migrate)
│   ├── models/                # Modelos SQLAlchemy
│   │   ├── __init__.py
│   │   ├── user.py            # Usuario, Rol
│   │   ├── order.py           # OrdenProduccion, DetalleOrden
│   │   ├── garment.py         # TipoPrenda, Talla, Componente
│   │   └── production.py      # RegistroProduccion, Saldo
│   ├── schemas/               # Serialización/validación (Marshmallow/Pydantic)
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── order.py
│   │   ├── garment.py
│   │   └── production.py
│   ├── api/                   # Blueprints REST
│   │   ├── __init__.py
│   │   ├── auth.py            # /api/auth/* (login, register, me)
│   │   ├── orders.py          # /api/orders/*
│   │   ├── garments.py        # /api/garments/*
│   │   └── production.py      # /api/production/*
│   ├── services/              # Lógica de negocio
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── order_service.py
│   │   ├── garment_service.py
│   │   └── production_service.py
│   └── utils/
│       ├── __init__.py
│       └── validators.py
├── migrations/                # Alembic migrations
├── tests/
│   ├── unit/
│   ├── integration/
│   └── conftest.py
├── requirements.txt
├── requirements-dev.txt
└── pytest.ini

frontend/
├── src/
│   ├── main.tsx               # Entry point
│   ├── App.tsx                # Root component + routes
│   ├── contexts/              # React Context (AuthContext)
│   │   └── AuthContext.tsx
│   ├── components/            # Componentes reutilizables
│   │   ├── Layout/
│   │   ├── Forms/
│   │   ├── Tables/
│   │   └── UI/
│   ├── pages/                 # Páginas por módulo
│   │   ├── Login.tsx
│   │   ├── Dashboard.tsx
│   │   ├── orders/
│   │   ├── garments/
│   │   └── production/
│   ├── services/              # API clients (Axios)
│   │   ├── api.ts
│   │   ├── auth.ts
│   │   ├── orders.ts
│   │   └── production.ts
│   ├── hooks/                 # Custom hooks
│   │   └── useAuth.ts
│   ├── types/                 # TypeScript interfaces
│   │   └── index.ts
│   └── utils/
├── tests/
├── index.html
├── package.json
├── tsconfig.json
├── vite.config.ts
└── tailwind.config.js         # Opcional: styling utility-first
```

**Structure Decision**: Option 2 (Web application) seleccionado. Backend Flask con blueprints modulares por dominio; Frontend React SPA con Vite, TypeScript, y arquitectura feature-based. Separación clara responsabilidades: API layer, services layer, models layer.

## Complexity Tracking

*Fill ONLY if Charter Check has violations that must be justified*

| Violation | Why Needed | Simpler Alternative Rejected Because |
|---|---|---|
| Repository pattern (services layer) | Aislar lógica de negocio de BD para testabilidad y localidad de cambio | Acceso directo a DB en blueprints acopla lógica a esquema |
| JWT stateless | Alineado con SPA React, sin servidor de sesiones | Flask-Login requiere cookies/CSRF, más complejo para SPA |
| Alembic migrations | Versionado de esquema BD requerido por charter | Migraciones manuales propensas a error |

## Implementation Concern Map

### IC-01 — Autenticación y Autorización

- **Purpose**: Gestión segura de identidad y control de acceso basado en roles (Admin, Diseño, Confección)
- **Relevant requirements**: FR-001, FR-002, FR-003, FR-014, NFR-003
- **Affected surfaces**: `backend/src/models/user.py`, `backend/src/api/auth.py`, `backend/src/services/auth_service.py`, `frontend/src/contexts/AuthContext.tsx`, `frontend/src/services/auth.ts`
- **Sequencing/depends-on**: none (fundamental, primera preocupación)
- **Risks**: Expiración/renovación tokens; protección rutas frontend por rol; almacenamiento seguro token (HttpOnly cookie vs localStorage)

### IC-02 — Gestión de Órdenes y Prendas

- **Purpose**: CRUD completo de órdenes de producción, prendas, tallas, componentes y sus especificaciones técnicas
- **Relevant requirements**: FR-004, FR-005, FR-006, FR-007, FR-015
- **Affected surfaces**: `backend/src/models/order.py`, `backend/src/models/garment.py`, `backend/src/api/orders.py`, `backend/src/api/garments.py`, `backend/src/services/order_service.py`, `backend/src/services/garment_service.py`, `frontend/src/pages/orders/`, `frontend/src/pages/garments/`
- **Sequencing/depends-on**: IC-01 (requiere usuario autenticado)
- **Risks**: Validación integridad referencial (orden-prenda-talla-componente); cascada de eliminaciones; consistencia cantidades objetivo vs componentes

### IC-03 — Registro de Producción y Cálculo de Saldos

- **Purpose**: Registro de eventos de corte/costura, cálculo automático saldos, historial, consultas de progreso
- **Relevant requirements**: FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, US-06, US-07, US-08, US-09, US-10
- **Affected surfaces**: `backend/src/models/production.py`, `backend/src/api/production.py`, `backend/src/services/production_service.py`, `frontend/src/pages/production/`, `frontend/src/services/production.ts`
- **Sequencing/depends-on**: IC-02 (requiere órdenes, prendas, componentes creados)
- **Risks**: Atomicidad registro + actualización saldos (transacciones BD); condiciones de carrera en registros concurrentes; validación stock componentes antes de permitir costura; performance consultas agregadas saldos

### IC-04 — Infraestructura y Despliegue Local

- **Purpose**: Configuración servidor local, migraciones BD, variables entorno, health checks, scripts de inicio
- **Relevant requirements**: C-001, C-004, NFR-001, NFR-002, NFR-003
- **Affected surfaces**: `backend/config.py`, `backend/migrations/`, `backend/requirements*.txt`, `docker-compose.yml` (opcional para dev), `frontend/.env`, scripts deploy/
- **Sequencing/depends-on**: none (puede paralelizarse)
- **Risks**: Configuración PostgreSQL local; permisos BD; variables secreto JWT; build frontend para producción; serving estáticos desde Flask o nginx
