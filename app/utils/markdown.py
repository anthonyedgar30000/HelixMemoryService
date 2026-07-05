from pathlib import Path
from uuid import uuid4

import frontmatter

from app.core.schemas import MemoryDocument, MemoryMetadata


class UnsafeMemoryPathError(ValueError):
    pass


def slugify(value: str) -> str:
    allowed = []
    for char in value.lower().strip():
        if char.isalnum():
            allowed.append(char)
        elif char in {" ", "-", "_"}:
            allowed.append("-")
    slug = "".join(allowed)
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug.strip("-") or str(uuid4())


def safe_relative_markdown_path(source: str, memory_root: Path) -> Path:
    candidate = Path(source)
    if candidate.is_absolute():
        raise UnsafeMemoryPathError("Memory source path must be relative")
    if candidate.suffix != ".md":
        candidate = candidate.with_suffix(".md")

    resolved_root = memory_root.resolve()
    resolved_path = (memory_root / candidate).resolve()

    if not resolved_path.is_relative_to(resolved_root):
        raise UnsafeMemoryPathError("Memory source path cannot escape memory root")

    return resolved_path


def default_source_for_metadata(metadata: MemoryMetadata) -> str:
    bucket = slugify(metadata.bucket)
    title = slugify(metadata.title)
    return f"{bucket}/{title}.md"


def parse_markdown_file(path: Path, memory_root: Path) -> MemoryDocument:
    post = frontmatter.load(path)
    metadata = MemoryMetadata(**post.metadata)

    relative_path = path.relative_to(memory_root)
    source = str(relative_path).replace("\\", "/")
    path_id = str(relative_path.with_suffix("")).replace("\\", "/")

    return MemoryDocument(
        id=metadata.id,
        path_id=path_id,
        source=source,
        metadata=metadata,
        content=post.content.strip(),
    )


def render_markdown(metadata: MemoryMetadata, content: str) -> str:
    post = frontmatter.Post(content.strip() + "\n")
    data = metadata.model_dump(mode="json")
    post.metadata = data
    return frontmatter.dumps(post)
