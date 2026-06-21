---
work_package_id: WP02
title: Order & Garment Management
dependencies:
- WP01
requirement_refs:
- FR-004
- FR-005
- FR-006
- FR-007
- FR-015
tracker_refs: []
planning_base_branch: feat/control-produccion-confeccion
merge_target_branch: feat/control-produccion-confeccion
branch_strategy: Planning artifacts for this mission were generated on feat/control-produccion-confeccion. During /spec-kitty.implement this WP may branch from a dependency-specific base, but completed changes must merge back into feat/control-produccion-confeccion unless the human explicitly redirects the landing branch.
subtasks:
- T005
- T006
- T007
- T008
- T009
- T021
agent: claude
shell_pid: '76438'
history: []
agent_profile: implementer-ivan
authoritative_surface: src/backend/api/orders
create_intent:
- src/backend/api/orders.py
- src/backend/api/garments.py
- src/models/orden.py
- src/models/garment.py
- src/models/componente.py
- src/models/talla.py
- frontend/src/pages/orders/
- frontend/src/pages/garments/
execution_mode: code_change
model: claude-sonnet-4
owned_files:
- src/backend/api/orders.py
- src/backend/api/garments.py
- src/models/orden.py
- src/models/garment.py
- src/models/componente.py
- src/models/talla.py
- frontend/src/pages/orders/
- frontend/src/pages/garments/
role: implementer
tags: []
---

## ⚡ Do This First: Load Agent Profile
> /ad-hoc-profile-load --profile implementer

## Objective
CRUD for orders, garment types, components, and tallas.

## Context
Builds on WP01 auth. Users (Diseño/Admin) create orders with prendas/tallas.

## Detailed Subtask Guidance

### T005 – Order Schema
`src/models/orden.py`: OrdenProduccion (id, fecha, estado, creado_por). Relación con DetalleOrden.

### T006 – Garment Models
`src/models/garment.py`: TipoPrenda, Componente (FK→TipoPrenda, FK→Talla), Talla.

### T007 – Order Creation API
`src/backend/api/orders.py`: POST /api/orders. Body: {detalles: [{tipo_prenda_id, talla_id, cantidad_objetivo}]}.

### T008 – Garment APIs
`src/backend/api/garments.py`: CRUD TipoPrenda, GET components, GET tallas.

### T009 – Component-Talla Association
`src/backend/api/garments.py`: POST/DELETE endpoints for component-talla links.

### T021 – Dashboard
`frontend/src/pages/orders/OrdersDashboard.tsx`: Progress bars, pending per prenda.

## Definition of Done
- [ ] Order model + migration
- [ ] Garment/component/talla models
- [ ] Order creation API functional
- [ ] Garment CRUD functional
- [ ] Dashboard shows progress
- [ ] All tests pass