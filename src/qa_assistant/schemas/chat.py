from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=100)
    query: str = Field(min_length=1, max_length=2000)
    top_k: int | None = Field(default=None, ge=1, le=10)


class RetrieveRequest(BaseModel):
    query: str = Field(min_length=1, max_length=2000)
    top_k: int | None = Field(default=None, ge=1, le=10)


class SourceItem(BaseModel):
    doc_id: str
    score: float
    snippet: str


class ChatResponse(BaseModel):
    session_id: str
    answer: str
    sources: list[SourceItem]
    latency_ms: int


class RetrieveResponse(BaseModel):
    query: str
    sources: list[SourceItem]

