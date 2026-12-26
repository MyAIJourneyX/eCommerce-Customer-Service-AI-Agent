# E-commerce Customer AI Agent

A GitHub-ready starter project for an e-commerce customer-support AI agent.

## Features
- React chat interface (Vite)
- FastAPI backend
- Mock mode works without an API key
- Optional OpenAI Responses API integration with tool calling
- Demo product search, order lookup, and FAQ retrieval
- PostgreSQL schema with pgvector extension
- Docker Compose setup
- Basic backend tests

> This is a starter implementation, not a production-ready commerce integration. Connect your real catalogue, order-management system, identity provider, and approved knowledge sources before deployment.

## Architecture

```mermaid
flowchart LR
  U[Customer] --> UI[React chat UI]
  UI --> API[FastAPI]
  API --> ORCH[Agent orchestration]
  ORCH --> TOOLS[Business tools]
  TOOLS --> CAT[Product catalogue]
  TOOLS --> ORD[Order service]
  TOOLS --> FAQ[Knowledge base]
  ORCH --> LLM[OpenAI model - optional]
  API --> DB[(PostgreSQL + pgvector)]
```

## Run locally

### 1. Requirements
- Python 3.11+
- Node.js 20+
- Docker Desktop (optional)
- OpenAI API key (optional; mock mode works without it)

### 2. Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

### 3. Frontend
In a second terminal:
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173

### 4. Optional OpenAI mode
Set `OPENAI_API_KEY` in `backend/.env` and set `USE_OPENAI=true`.
The sample tools use demo data. Review and adapt tool schemas and authorization before connecting live systems.

## API
- `GET /health`
- `POST /chat` with JSON `{ "message": "...", "session_id": "demo" }`

## Docker
From the project root:
```bash
docker compose up --build
```
Frontend: http://localhost:5173  
Backend: http://localhost:8000

## GitHub
```bash
git init
git add .
git commit -m "Initial e-commerce customer AI agent"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/ecommerce-customer-ai-agent.git
git push -u origin main
```

## Before production
- Add authentication and per-user authorization.
- Verify order ownership before returning order data.
- Use real inventory, pricing, shipping, and returns APIs.
- Add human handoff and escalation.
- Add rate limiting, abuse controls, audit logging, and monitoring.
- Protect secrets; never commit `.env`.
- Add privacy, retention, consent, and deletion controls.
- Evaluate prompt injection and tool misuse.
- Add integration, load, security, and accessibility tests.
