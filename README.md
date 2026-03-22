# DasAutoPrice

Tutorial project for tracking car price dynamics.

## Stack

- Backend: FastAPI + SQLModel + SQLite
- Frontend: Vue 3 + Vite + TypeScript + Pinia + Tailwind + Chart.js

## Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

## Frontend

```bash
cd frontend
npm install
npm run dev
```

## Production idea

- backend runs as FastAPI service
- frontend is built with npm run build
- serve dist/ using nginx or Caddy
