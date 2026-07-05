from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    memory_root: Path = Path("memory")
    chroma_path: Path = Path("embeddings/chroma")
    chroma_collection: str = "helix_memory_v0"


settings = Settings()
