import asyncio

from qa_assistant.core.config import Settings
from qa_assistant.infra.llm.mock_provider import MockProvider
from qa_assistant.infra.memory.in_memory_store import InMemoryConversationStore
from qa_assistant.services.chat_service import ChatService
from qa_assistant.services.retrieval_service import RetrievalService


def test_chat_service_should_return_answer_and_sources() -> None:
    settings = Settings()
    service = ChatService(
        settings=settings,
        llm_provider=MockProvider(),
        memory_store=InMemoryConversationStore(max_history_turns=3),
        retrieval_service=RetrievalService(),
    )
    resp = asyncio.run(service.chat(session_id="s1", query="什么是RAG", top_k=2))
    assert resp.answer
    assert resp.session_id == "s1"
    assert len(resp.sources) <= 2
