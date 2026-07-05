from pathlib import Path

from app.utils.markdown import parse_markdown_file


def test_parse_markdown_file() -> None:
    memory_root = Path("memory")
    path = memory_root / "governance" / "ai-access-governance.md"

    document = parse_markdown_file(path, memory_root)

    assert str(document.id) == "8c5c3b2e-4d91-4cb8-a3d4-3e73b8fbc981"
    assert document.path_id == "governance/ai-access-governance"
    assert document.metadata.title == "AI Access Governance"
    assert "ai" in document.metadata.tags
    assert document.source == "governance/ai-access-governance.md"
