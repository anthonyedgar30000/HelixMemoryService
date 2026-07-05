from fastapi import APIRouter, HTTPException

from app.core.config import settings
from app.core.schemas import MemoryResponse, MemoryWriteRequest, SearchRequest, SearchResponse
from app.services.embedding_store import ChromaVectorStore
from app.services.memory_store import DuplicateMemoryIdError, MemoryNotFoundError, MemoryStore
from app.services.search_service import SearchService

router = APIRouter()


def get_memory_store() -> MemoryStore:
    return MemoryStore(memory_root=settings.memory_root)


def get_vector_store() -> ChromaVectorStore:
    return ChromaVectorStore(
        persist_path=str(settings.chroma_path),
        collection_name=settings.chroma_collection,
    )


def to_memory_response(document) -> MemoryResponse:
    return MemoryResponse(
        id=str(document.id),
        path_id=document.path_id,
        source=document.source,
        metadata=document.metadata,
        content=document.content,
    )


@router.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "helix-memory", "version": "0.0.1"}


@router.post("/search", response_model=SearchResponse)
def search_memory(request: SearchRequest) -> SearchResponse:
    search_service = SearchService(memory_store=get_memory_store(), vector_store=get_vector_store())
    return search_service.search(query=request.query, limit=request.limit)


@router.get("/memory/{document_id}", response_model=MemoryResponse)
def get_memory(document_id: str) -> MemoryResponse:
    document = get_memory_store().get_by_id(document_id)
    if document is None:
        raise HTTPException(status_code=404, detail="Memory document not found")
    return to_memory_response(document)


@router.post("/add", response_model=MemoryResponse, status_code=201)
def add_memory(request: MemoryWriteRequest) -> MemoryResponse:
    try:
        document = get_memory_store().add(
            metadata=request.metadata,
            content=request.content,
            source=request.source,
        )
        get_vector_store().upsert_document(document)
        return to_memory_response(document)
    except DuplicateMemoryIdError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    except FileExistsError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/update", response_model=MemoryResponse)
def update_memory(request: MemoryWriteRequest) -> MemoryResponse:
    try:
        document = get_memory_store().update(
            metadata=request.metadata,
            content=request.content,
            source=request.source,
        )
        get_vector_store().upsert_document(document)
        return to_memory_response(document)
    except MemoryNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
