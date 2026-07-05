from pathlib import Path

from app.core.schemas import MemoryDocument, MemoryMetadata
from app.utils.markdown import (
    default_source_for_metadata,
    parse_markdown_file,
    render_markdown,
    safe_relative_markdown_path,
)


class DuplicateMemoryIdError(ValueError):
    pass


class MemoryNotFoundError(LookupError):
    pass


class MemoryStore:
    def __init__(self, memory_root: Path) -> None:
        self.memory_root = memory_root
        self.memory_root.mkdir(parents=True, exist_ok=True)

    def list_markdown_files(self) -> list[Path]:
        return sorted(self.memory_root.rglob("*.md"))

    def load_all(self) -> list[MemoryDocument]:
        return [parse_markdown_file(path, self.memory_root) for path in self.list_markdown_files()]

    def get_by_id(self, document_id: str) -> MemoryDocument | None:
        for document in self.load_all():
            if str(document.id) == document_id:
                return document
        return None

    def _find_path_by_id(self, document_id: str) -> Path | None:
        for path in self.list_markdown_files():
            document = parse_markdown_file(path, self.memory_root)
            if str(document.id) == document_id:
                return path
        return None

    def add(self, metadata: MemoryMetadata, content: str, source: str | None = None) -> MemoryDocument:
        if self.get_by_id(str(metadata.id)) is not None:
            raise DuplicateMemoryIdError(f"Memory document already exists: {metadata.id}")

        relative_source = source or default_source_for_metadata(metadata)
        path = safe_relative_markdown_path(relative_source, self.memory_root)
        if path.exists():
            raise FileExistsError(f"Memory source already exists: {relative_source}")

        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_markdown(metadata, content), encoding="utf-8")
        return parse_markdown_file(path, self.memory_root)

    def update(self, metadata: MemoryMetadata, content: str, source: str | None = None) -> MemoryDocument:
        existing_path = self._find_path_by_id(str(metadata.id))
        if existing_path is None:
            raise MemoryNotFoundError(f"Memory document not found: {metadata.id}")

        target_path = safe_relative_markdown_path(source, self.memory_root) if source else existing_path
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_text(render_markdown(metadata, content), encoding="utf-8")

        if target_path != existing_path:
            existing_path.unlink()

        return parse_markdown_file(target_path, self.memory_root)
