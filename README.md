# Real-Time Q&A Dashboard

This workspace contains a FastAPI backend and a Next.js frontend for a real-time Q&A dashboard.

Structure:
- `backend/` - FastAPI app, SQLite via SQLModel, WebSocket broadcasting
- `frontend/` - Next.js app (pages: index, forum, login, register)

Run backend:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Run frontend:

```bash
cd frontend
npm install
npm run dev
```

