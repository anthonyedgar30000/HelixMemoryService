from typing import Protocol

import chromadb

from app.core.schemas import MemoryDocument, SearchResult


class VectorStore(Protocol):
    def index_documents(self, documents: list[MemoryDocument]) -> None:
        ...

    def upsert_document(self, document: MemoryDocument) -> None:
        ...

    def search(self, query: str, limit: int = 5) -> list[SearchResult]:
        ...


class ChromaVectorStore:
    def __init__(self, persist_path: str, collection_name: str) -> None:
        self.client = chromadb.PersistentClient(path=persist_path)
        self.collection = self.client.get_or_create_collection(name=collection_name)

    @staticmethod
    def _metadata(document: MemoryDocument) -> dict[str, str]:
        return {
            "title": document.metadata.title,
            "bucket": document.metadata.bucket,
            "priority": document.metadata.priority,
            "status": document.metadata.status,
            "tags": ",".join(document.metadata.tags),
            "tenant": document.metadata.tenant,
            "confidence": document.metadata.confidence,
            "updated": str(document.metadata.updated),
            "source": document.source,
            "path_id": document.path_id,
        }

    def index_documents(self, documents: list[MemoryDocument]) -> None:
        for document in documents:
            self.upsert_document(document)

    def upsert_document(self, document: MemoryDocument) -> None:
        self.collection.upsert(
            ids=[str(document.id)],
            documents=[document.content],
            metadatas=[self._metadata(document)],
        )

    def search(self, query: str, limit: int = 5) -> list[SearchResult]:
        results = self.collection.query(query_texts=[query], n_results=limit)

        search_results: list[SearchResult] = []
        ids = results.get("ids", [[]])[0]
        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        for document_id, content, metadata, distance in zip(
            ids, documents, metadatas, distances, strict=False
        ):
            score = max(0.0, 1.0 - float(distance))
            tags = str(metadata.get("tags", ""))

            search_results.append(
                SearchResult(
                    id=document_id,
                    title=str(metadata["title"]),
                    bucket=str(metadata["bucket"]),
                    priority=metadata["priority"],
                    status=metadata["status"],
                    tags=tags.split(",") if tags else [],
                    tenant=str(metadata["tenant"]),
                    confidence=metadata["confidence"],
                    score=score,
                    source=str(metadata["source"]),
                    path_id=str(metadata["path_id"]),
                    excerpt=str(content)[:300],
                )
            )

        return search_results
