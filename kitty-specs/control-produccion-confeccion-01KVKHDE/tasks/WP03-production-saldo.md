---
work_package_id: WP03
title: Production Ledger & Saldo Calculation
dependencies:
- WP02
requirement_refs:
- FR-008
- FR-009
- FR-010
- FR-011
- FR-012
- FR-013
tracker_refs: []
planning_base_branch: feat/control-produccion-confeccion
merge_target_branch: feat/control-produccion-confeccion
branch_strategy: Planning artifacts for this mission were generated on feat/control-produccion-confeccion. During /spec-kitty.implement this WP may branch from a dependency-specific base, but completed changes must merge back into feat/control-produccion-confeccion unless the human explicitly redirects the landing branch.
subtasks:
- T010
- T011
- T012
- T013
- T022
- T023
agent: claude
shell_pid: '76438'
history: []
agent_profile: implementer-ivan
authoritative_surface: src/backend/api/production
create_intent:
- src/backend/api/production.py
- src/models/produccion.py
- frontend/src/pages/production/
execution_mode: code_change
model: claude-sonnet-4
owned_files:
- src/backend/api/production.py
- src/models/produccion.py
- frontend/src/pages/production/
role: implementer
tags: []
---

## ⚡ Do This First: Load Agent Profile
> /ad-hoc-profile-load --profile implementer

## Objective
Record corte/costura events and auto-calculate saldo pendiente.

## Context
After orders (WP02), users register cut/sew events. Saldo updates atomically.

## Detailed Subtask Guidance

### T010 – Production Event Schema
`src/models/produccion.py`: RegistroProduccion with tipo_registro (CORTE|COSTURA), FKs.

### T011 – Corte Handling
`src/backend/api/production.py`: POST /api/production/corte. Validates componente_id.

### T012 – Costura Handling
`src/backend/api/production.py`: POST /api/production/costura. Validates remaining saldo.

### T013 – Balance Calculation
`src/models/saldo.py`: saldo_pendiente = objetivo - SUM(cantidad).

### T022 – Statistics Visualization
`frontend/src/pages/production/StatsPanel.tsx`: Bar chart.

### T023 – Query Performance
Indexes on (detalle_orden_id), (componente_id), (orden_id, tipo_prenda_id, talla_id).

## Definition of Done
- [ ] Corte endpoint
- [ ] Costura endpoint with saldo validation
- [ ] Auto-balance update correct
- [ ] Statistics UI renders
- [ ] Indexes created
- [ ] Tests pass