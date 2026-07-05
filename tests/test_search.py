from pathlib import Path

from app.services.embedding_store import ChromaVectorStore
from app.services.memory_store import MemoryStore
from app.services.search_service import SearchService


def test_search_service_returns_ai_access_governance(tmp_path: Path) -> None:
    memory_store = MemoryStore(memory_root=Path("memory"))
    vector_store = ChromaVectorStore(
        persist_path=str(tmp_path / "chroma"),
        collection_name="test_helix_memory",
    )
    search_service = SearchService(memory_store=memory_store, vector_store=vector_store)

    response = search_service.search(query="AI Access Governance", limit=5)

    assert response.query == "AI Access Governance"
    assert len(response.results) >= 1
    assert any(result.title == "AI Access Governance" for result in response.results)
