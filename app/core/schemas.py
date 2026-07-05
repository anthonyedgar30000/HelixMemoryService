from datetime import date
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field


Priority = Literal["P0", "P1", "P2", "P3"]
Status = Literal["draft", "active", "approved", "deprecated", "archived"]
Confidence = Literal["low", "medium", "high"]


class MemoryMetadata(BaseModel):
    id: UUID
    title: str
    bucket: str
    priority: Priority
    status: Status
    tags: list[str] = Field(default_factory=list)
    tenant: str = "default"
    confidence: Confidence = "medium"
    updated: date


class MemoryDocument(BaseModel):
    id: UUID
    path_id: str
    source: str
    metadata: MemoryMetadata
    content: str


class MemoryWriteRequest(BaseModel):
    metadata: MemoryMetadata
    content: str = Field(min_length=1)
    source: str | None = Field(
        default=None,
        description="Optional relative markdown path under memory/. Example: governance/ai-access.md",
    )


class MemoryResponse(BaseModel):
    id: str
    path_id: str
    source: str
    metadata: MemoryMetadata
    content: str


class SearchRequest(BaseModel):
    query: str = Field(min_length=1)
    limit: int = Field(default=5, ge=1, le=20)


class SearchResult(BaseModel):
    id: str
    title: str
    bucket: str
    priority: Priority
    status: Status
    tags: list[str]
    tenant: str
    confidence: Confidence
    score: float
    source: str
    path_id: str
    excerpt: str


class SearchResponse(BaseModel):
    query: str
    results: list[SearchResult]
