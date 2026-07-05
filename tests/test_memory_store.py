from pathlib import Path
from uuid import uuid4

from app.core.schemas import MemoryMetadata
from app.services.memory_store import MemoryStore


def test_memory_store_loads_markdown_documents() -> None:
    store = MemoryStore(memory_root=Path("memory"))
    documents = store.load_all()
    assert len(documents) >= 1
    assert any(document.metadata.title == "AI Access Governance" for document in documents)


def test_memory_store_get_by_id() -> None:
    store = MemoryStore(memory_root=Path("memory"))
    document = store.load_all()[0]
    result = store.get_by_id(str(document.id))
    assert result is not None
    assert result.id == document.id


def test_memory_store_add_and_update(tmp_path: Path) -> None:
    store = MemoryStore(memory_root=tmp_path / "memory")
    metadata = MemoryMetadata(
        id=uuid4(),
        title="Test Memory",
        bucket="research",
        priority="P1",
        status="draft",
        tags=["test"],
        tenant="default",
        confidence="medium",
        updated="2026-07-04",
    )

    created = store.add(metadata=metadata, content="Initial content")
    assert created.metadata.title == "Test Memory"

    updated = store.update(metadata=metadata, content="Updated content")
    assert updated.content == "Updated content"
