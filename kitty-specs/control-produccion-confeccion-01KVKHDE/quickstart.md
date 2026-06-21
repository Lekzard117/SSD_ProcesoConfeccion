# Quickstart Guide

## Prerequisites
- **Python 3.11+** and **Node 20+** installed locally
- **PostgreSQL 15+** running (or use Docker).
- **Git** for version control.

## 1. Clone the repository
```bash
git clone https://github.com/your-org/your-repo.git
cd your-repo
```

## 2. Set up a virtual environment for the backend
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
```

## 3. Configure the database
```dotenv
# In backend/.env (create this file)
DATABASE_URL=postgresql+psycopg2://user:pass@localhost:5432/ssd_produccion
JWT_SECRET_KEY=supersecretkey
```
Create the database, then run migrations:
```bash
alembic upgrade head
```

## 4. Start the backend
```bash
flask run --app backend/app.py --debug
``` 
The API will serve on `http://localhost:5000`.

## 5. Set up the frontend
```bash
cd frontend
npm install
```

## 6. Start the frontend development server
```bash
npm run dev
``` 
The SPA will be hot‑reloaded at `http://localhost:5173`.

## 7. Basic usage
1. **Sign up / login**: Use the Auth UI to create a user (Admin, Diseño, Confección).
2. **Create an order**: Navigate to *Orders* → *New Order* and fill the details.
3. **Track progress**: Use *Production* → *Register Cut / Sew* to record events.

## 8. Running tests
```bash
# Backend tests
pytest
# Frontend tests
npm test
```

## 9. Production build (optional)
```bash
# Build frontend assets
npm run build
# Static files are placed in backend/static/
```

You can serve the production build with a WSGI server and a reverse proxy (NGINX). Refer to the `docs/deployment.md` for a sample configuration.

---

**Tip:** For a quick local demo, you can run everything in a single terminal using `docker-compose` (if Docker is available) by executing:
```bash
docker-compose up
```
This will spin up PostgreSQL, the Flask app, and the React frontend.
