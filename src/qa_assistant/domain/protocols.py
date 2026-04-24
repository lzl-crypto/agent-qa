from typing import Protocol

from qa_assistant.domain.models import ConversationTurn, RetrievalResult


class LLMProviderProtocol(Protocol):
    async def generate(self, messages: list[dict[str, str]], timeout_seconds: int) -> str:
        ...


class RetrieverProtocol(Protocol):
    def retrieve(self, query: str, top_k: int) -> list[RetrievalResult]:
        ...


class MemoryStoreProtocol(Protocol):
    def get_history(self, session_id: str) -> list[ConversationTurn]:
        ...

    def append_turn(self, session_id: str, role: str, content: str) -> None:
        ...

