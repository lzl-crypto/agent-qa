from time import perf_counter

from qa_assistant.core.config import Settings
from qa_assistant.core.errors import ProviderError
from qa_assistant.domain.models import ConversationTurn, RetrievalResult
from qa_assistant.domain.protocols import LLMProviderProtocol, MemoryStoreProtocol
from qa_assistant.schemas.chat import ChatResponse, SourceItem
from qa_assistant.services.retrieval_service import RetrievalService


class ChatService:
    def __init__(
        self,
        settings: Settings,
        llm_provider: LLMProviderProtocol,
        memory_store: MemoryStoreProtocol,
        retrieval_service: RetrievalService,
    ) -> None:
        self._settings = settings
        self._llm = llm_provider
        self._memory = memory_store
        self._retrieval = retrieval_service

    async def chat(self, session_id: str, query: str, top_k: int | None = None) -> ChatResponse:
        started = perf_counter()
        resolved_top_k = top_k or self._settings.top_k
        history = self._memory.get_history(session_id=session_id)
        sources = self._retrieval.retrieve(query=query, top_k=resolved_top_k)
        messages = self._build_messages(query=query, history=history, sources=sources)
        try:
            answer = await self._llm.generate(
                messages=messages,
                timeout_seconds=self._settings.request_timeout_seconds,
            )
        except Exception as exc:
            if isinstance(exc, ProviderError):
                raise
            raise ProviderError(str(exc)) from exc
        self._memory.append_turn(session_id=session_id, role="user", content=query)
        self._memory.append_turn(session_id=session_id, role="assistant", content=answer)
        latency_ms = int((perf_counter() - started) * 1000)
        source_items = [
            SourceItem(doc_id=item.doc_id, score=round(item.score, 4), snippet=item.snippet)
            for item in sources
        ]
        return ChatResponse(
            session_id=session_id,
            answer=answer,
            sources=source_items,
            latency_ms=latency_ms,
        )

    def build_retrieve_only(self, query: str, top_k: int | None = None) -> list[SourceItem]:
        resolved_top_k = top_k or self._settings.top_k
        sources = self._retrieval.retrieve(query=query, top_k=resolved_top_k)
        return [SourceItem(doc_id=s.doc_id, score=round(s.score, 4), snippet=s.snippet) for s in sources]

    def _build_messages(
        self,
        query: str,
        history: list[ConversationTurn],
        sources: list[RetrievalResult],
    ) -> list[dict[str, str]]:
        system_prompt = (
            "你是一名企业智能问答助手。请严格依据已给出的检索上下文回答；"
            "若上下文不足，请明确说明不确定。输出应简洁并可执行。"
        )
        context = "\n".join([f"[{s.doc_id}] {s.snippet}" for s in sources]) or "无可用检索上下文。"
        history_msgs: list[dict[str, str]] = []
        for turn in history[-self._settings.max_history_turns * 2 :]:
            history_msgs.append({"role": turn.role, "content": turn.content})
        return [
            {"role": "system", "content": system_prompt},
            {"role": "system", "content": f"检索上下文:\n{context}"},
            *history_msgs,
            {"role": "user", "content": query},
        ]
