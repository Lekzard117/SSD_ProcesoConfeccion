# Research Findings

## Technical Decisions Made

| Decision | Rationale |
|---|---|
| **Backend framework**: Flask 3.x with blueprints | Lightweight, well‑documented, sufficient for a small MVC API.  Flask‑JWT‑Extended simplifies stateless auth and is actively maintained.
| **Object‑Relational Mapper**: SQLAlchemy 2.x with Alembic | Provides migration support and powerful querying.  Pattern supports separation of models and services.
| **Authentication**: JWT (HS256) via flask‑jwt‑extended | Stateless tokens simplify single‑page‑applications and avoid session cookies.  Tokens stored in browser localStorage and sent in the `Authorization: Bearer …` header.
| **Frontend**: React 18 + Vite + TypeScript | Fast dev server, native ES‑module support, widely adopted tooling.  Vite bundles a production build that can be served as static files by Flask or an independent web server.
| **HTTP Client**: Axios | Familiar, easy to integrate with JWT and global interceptors for request/response handling.
| **Testing**: Pytest (backend) + Vitest + React Testing Library (frontend) | Mature frameworks, clear assertion syntax, compatible with CI.
| **Deployment**: Pure server‑side (Gunicorn + Nginx proxy) on Linux, no containers.  PostgreSQL available locally. | Matches charter requirement of “despliegue local sin contenedores”.
| **Performance expectation**: API responses < 1 s for CRUD operations, frontend < 3 s initial load. | Derived from charter and domain constraints on “respuesta < 5 s”.

## Future Work / Pending Clarifications

- **Database schema**: Generation will follow domain model; no major decisions pending.  Using `enum` types for `Estado` values.
- **Security hardening**: Rate‑limiting, CSRF on state‑changing requests (handled via JWT CSRF tokens) and input validation.
- **Monitoring**: Basic health endpoint; no external monitoring per charter.

*(No further research required to move to design.)*