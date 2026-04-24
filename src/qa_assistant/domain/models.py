from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class ConversationTurn:
    role: str
    content: str
    timestamp: datetime


@dataclass(slots=True)
class DocumentChunk:
    doc_id: str
    text: str


@dataclass(slots=True)
class RetrievalResult:
    doc_id: str
    score: float
    snippet: str

