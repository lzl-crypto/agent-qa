from functools import lru_cache

from qa_assistant.core.config import Settings, get_settings
from qa_assistant.domain.protocols import LLMProviderProtocol
from qa_assistant.infra.llm.mock_provider import MockProvider
from qa_assistant.infra.llm.openai_provider import OpenAIProvider
from qa_assistant.infra.memory.in_memory_store import InMemoryConversationStore
from qa_assistant.services.chat_service import ChatService
from qa_assistant.services.retrieval_service import RetrievalService


@lru_cache(maxsize=1)
def get_memory_store() -> InMemoryConversationStore:
    settings = get_settings()
    return InMemoryConversationStore(max_history_turns=settings.max_history_turns)


@lru_cache(maxsize=1)
def get_retrieval_service() -> RetrievalService:
    return RetrievalService()


@lru_cache(maxsize=1)
def get_llm_provider() -> LLMProviderProtocol:
    settings = get_settings()
    if settings.llm_provider.lower() == "openai":
        return OpenAIProvider(
            api_key=settings.openai_api_key,
            base_url=settings.openai_base_url,
            model=settings.openai_model,
        )
    return MockProvider()


def get_chat_service() -> ChatService:
    settings: Settings = get_settings()
    return ChatService(
        settings=settings,
        llm_provider=get_llm_provider(),
        memory_store=get_memory_store(),
        retrieval_service=get_retrieval_service(),
    )

