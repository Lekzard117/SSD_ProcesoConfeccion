# Implementation Concern Map

This map decomposes the technical architecture into focused areas of concern to guide the task generation process. These are not executable work packages, but logical boundaries of implementation.

### IC-01 — Identity and Access Management (IAM)
- **Purpose**: Secure the system via JWT-based authentication and role-based access control (RBAC).
- **Relevant requirements**: FR-001, FR-002, FR-003, FR-014
- **Affected surfaces**: 
  - `backend/src/models/user.py`
  - `backend/src/api/auth.py`
  - `backend/src/services/auth_service.py`
  - `frontend/src/contexts/AuthContext.tsx`
  - `frontend/src/services/auth.ts`
- **Sequencing/depends-on**: none (foundation)
- **Risks**: Token storage security; role-leakage on frontend routes; session expiration handling.

### IC-02 — Core Domain Configuration (Orders & Garments)
- **Purpose**: Implement the foundational setup of garment types, sizes, and the creation of production orders.
- **Relevant requirements**: FR-004, FR-005, FR-006, FR-007, FR-015
- **Affected surfaces**: 
  - `backend/src/models/order.py`, `backend/src/models/garment.py`
  - `backend/src/api/orders.py`, `backend/src/api/garments.py`
  - `backend/src/services/order_service.py`, `backend/src/services/garment_service.py`
  - `frontend/src/pages/orders/`, `frontend/src/pages/garments/`
- **Sequencing/depends-on**: IC-01
- **Risks**: Referential integrity for Order $\rightarrow$ Garment $\rightarrow$ Size hierarchy; data validation for objective quantities.

### IC-03 — Production Execution & Ledger (Corte & Costura)
- **Purpose**: Implement the transactional recording of production events and the automatic derivation of production balances.
- **Relevant requirements**: FR-008, FR-009, FR-010, FR-011, FR-012, FR-013
- **Affected surfaces**: 
  - `backend/src/models/production.py`
  - `backend/src/api/production.py`
  - `backend/src/services/production_service.py`
  - `frontend/src/pages/production/`
  - `frontend/src/services/production.ts`
- **Sequencing/depends-on**: IC-02
- **Risks**: Atomicity of registration and balance updates; race conditions during concurrent updates; correctness of the "Saldos" (Balance) calculation logic.

### IC-04 — Local Infrastructure & Environment
- **Purpose**: Establish the local server environment, database schema versioning, and initial deployment scripts.
- **Relevant requirements**: C-001, C-004, NFR-001, NFR-002
- **Affected surfaces**: 
  - `backend/config.py`, `backend/migrations/`
  - `backend/requirements.txt`
  - `backend/app.py` (Flask Factory)
  - `frontend/vite.config.ts`
- **Sequencing/depends-on**: none
- **Risks**: PostgreSQL connection stability; database migration failures on local install; cross-origin (CORS) configuration between React and Flask.
