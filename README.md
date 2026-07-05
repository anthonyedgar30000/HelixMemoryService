# HELIX Memory Service v0

Local-first external memory lookup service for ChatGPT, Claude, Azure OpenAI, and eventually HELIX.

This is not HELIX. It is the first reusable HELIX component.

## v0 Capabilities

- Markdown memory files
- YAML front matter metadata
- UUID canonical document IDs
- ChromaDB local vector index
- FastAPI REST API
- Add, update, search, and retrieve memory documents

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
uvicorn app.main:app --reload
```

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest
uvicorn app.main:app --reload
```

## API

- `GET /health`
- `POST /add`
- `POST /update`
- `POST /search`
- `GET /memory/{id}`

Open API docs at:

```text
http://127.0.0.1:8000/docs
```

## Source of truth

Markdown files in `memory/` are the source of truth.
ChromaDB is only a searchable index.

## Save Point

`SAVEPOINT-0001` represents the first complete v0 vertical slice: markdown metadata, UUID identity, ChromaDB indexing, search, source retrieval, add, and update APIs.
