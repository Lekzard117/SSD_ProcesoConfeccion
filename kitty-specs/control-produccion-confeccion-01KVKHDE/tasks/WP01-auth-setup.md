---
work_package_id: WP01
title: Identity & Access Management
dependencies: []
requirement_refs:
- FR-001
- FR-002
- FR-003
- FR-014
tracker_refs: []
planning_base_branch: feat/control-produccion-confeccion
merge_target_branch: feat/control-produccion-confeccion
branch_strategy: Planning artifacts for this mission were generated on feat/control-produccion-confeccion. During /spec-kitty.implement this WP may branch from a dependency-specific base, but completed changes must merge back into feat/control-produccion-confeccion unless the human explicitly redirects the landing branch.
base_branch: kitty/mission-control-produccion-confeccion-01KVKHDE
base_commit: db120183e30530a47e6ce02b5f56e2559fe20924
created_at: '2026-06-21T05:02:29.957107+00:00'
subtasks:
- T001
- T002
- T003
- T004
- T016
- T017
- T019
- T020
agent: claude
shell_pid: '76438'
history: []
agent_profile: implementer-ivan
authoritative_surface: src/backend/api/auth
create_intent:
- src/backend/api/auth.py
- src/frontend/src/contexts/AuthContext.tsx
- src/models/user.py
- tests/api/test_auth.py
execution_mode: code_change
model: claude-sonnet-4
owned_files:
- src/backend/api/auth.py
- src/frontend/src/contexts/AuthContext.tsx
- src/models/user.py
- tests/api/test_auth.py
role: implementer
tags: []
---

## ⚡ Do This First: Load Agent Profile
> /ad-hoc-profile-load --profile implementer

## Objective
Implement JWT authentication with role‑based access control (Admin, Diseño, Confección).

## Context
Three roles. All APIs enforce RBAC. JWT tokens (HS256, 24h expiry) issued on login, stored in localStorage.

## Detailed Subtask Guidance

### T001 – Identity Workflow
`src/backend/config.py`: Add JWT_SECRET_KEY from env.

### T002 – Auth Layer
`src/backend/extensions.py`: Initialize JWTManager(app) with Bearer token header.

### T003 – User Registration API
`src/backend/api/auth.py`: POST /api/auth/register. Fields: cedula, nombre, rol, password. Hash with bcrypt.

### T004 – User Session Management
`src/backend/api/auth.py`: POST /api/auth/login, /logout, /logout_all. Issue/revoke JWT.

### T016 – Flask-JWT-Extended Config
`src/backend/extensions.py`: 24h expiry, blacklist enabled.

### T017 – REST API Contracts
`contracts/auth.openapi.yaml`: Document auth endpoints.

### T019 – Auth Context in React
`src/frontend/src/contexts/AuthContext.tsx`: login/logout/hasRole, localStorage token.

### T020 – Rate Limit UI Feedback
`src/frontend/src/components/UI/RateLimitAlert.tsx`: Toast on 429.

## Test Strategy
Unit: JWT, bcrypt. Integration: login flow. Non‑func: rate limit.

## Definition of Done
- [ ] Register creates user with hashed password
- [ ] Login returns valid JWT
- [ ] Logout blacklists token
- [ ] Rate limit enforced (5 attempts / 15 min per IP)