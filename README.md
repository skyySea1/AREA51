# AREA51

AREA51 is a modular monolith for AI experiments. It keeps the backend, notebooks, and future UI in one repo so experiments can move fast.

## Repo layout
- app/ - RAG and agent experiments (notebooks/scripts)
- fastapi-app/ - backend API service for AI and data access
- frontend/ - planned UI (not yet in repo)

## Roadmap
- Phase 1: stabilize the AI backend and core RAG flow.
- Phase 2: organize experiment runs, configs, and reusable helpers.
- Phase 3: ship the first frontend for running and comparing experiments.

## Docs
- See [fastapi-app/README.md](fastapi-app/README.md) for backend usage.



# todos
- hybrid search
- Reranker (Bert)
- tavily integration
- Wiki as source of truth integration
