from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_search_endpoint_returns_results() -> None:
    response = client.post("/search", json={"query": "AI Access Governance", "limit": 5})
    assert response.status_code == 200
    data = response.json()
    assert data["query"] == "AI Access Governance"
    assert len(data["results"]) >= 1


def test_get_memory_by_id_returns_document() -> None:
    document_id = "8c5c3b2e-4d91-4cb8-a3d4-3e73b8fbc981"
    response = client.get(f"/memory/{document_id}")
    assert response.status_code == 200
    assert response.json()["id"] == document_id
