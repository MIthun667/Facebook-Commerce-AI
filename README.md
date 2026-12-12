# Facebook Commerce AI

A multi-tenant AI commerce assistant for Facebook sellers. Each business gets its own catalog, inventory and orders, and a chat assistant that answers questions about the business by calling tools against that tenant's data.

## Features

- **Multi-tenant SaaS foundation**: tenants, memberships with roles, subscription plans, JWT auth with tenant context on every request.
- **Tenant-isolated catalog**: products, variants, categories and inventory movements, always scoped to the current business.
- **LangGraph agent**: a business assistant graph that picks read-only tools (`list_products`, product and inventory lookups) and answers from real data.
- **Local LLM**: runs on [Ollama](https://ollama.com), so no data leaves your machine.
- **Chat UI**: Next.js chat with rich tool-result cards for product lists and inventory.

## Stack

| Layer | Tech |
|---|---|
| Backend | FastAPI, SQLAlchemy 2 (async), Alembic, PostgreSQL + pgvector, Redis |
| AI | LangGraph, Ollama |
| Frontend | Next.js 16, React 19, Tailwind CSS 4, TanStack Query, Zustand |
| Infra | Docker Compose |

## Run locally

```bash
cp .env.example .env            # set SECRET_KEY and OLLAMA_MODEL
docker compose up -d            # PostgreSQL (pgvector) and Redis

cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload

cd ../frontend
npm install
npm run dev                     # http://localhost:3000
```

## Status

Work in progress. The agent tools are read-only; write actions (orders, stock updates) are next.
