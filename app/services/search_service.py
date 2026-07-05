from app.core.schemas import SearchResponse
from app.services.embedding_store import VectorStore
from app.services.memory_store import MemoryStore


class SearchService:
    def __init__(self, memory_store: MemoryStore, vector_store: VectorStore) -> None:
        self.memory_store = memory_store
        self.vector_store = vector_store

    def rebuild_index(self) -> None:
        documents = self.memory_store.load_all()
        self.vector_store.index_documents(documents)

    def search(self, query: str, limit: int = 5) -> SearchResponse:
        self.rebuild_index()
        results = self.vector_store.search(query=query, limit=limit)
        return SearchResponse(query=query, results=results)
