# Azure Test Notes

For first Azure testing, deploy as a simple container app or App Service container.

## Local container test

```bash
docker build -t helix-memory:v0 .
docker run -p 8000:8000 helix-memory:v0
```

## Health check

```bash
curl http://localhost:8000/health
```

## Search test

```bash
curl -X POST http://localhost:8000/search \
  -H "Content-Type: application/json" \
  -d '{"query":"AI Access Governance","limit":5}'
```

## Notes

- Markdown remains the source of truth.
- ChromaDB index is local to the app filesystem.
- For durable Azure deployment, mount persistent storage for `embeddings/chroma` and `memory`, or use a later Azure-native storage design.
