from qa_assistant.domain.models import DocumentChunk, RetrievalResult
from qa_assistant.domain.protocols import RetrieverProtocol
from qa_assistant.infra.retrieval.tfidf_retriever import TfidfRetriever

DEFAULT_KNOWLEDGE_BASE = [
    DocumentChunk(
        doc_id="kb-001",
        text="智能问答助手通常由检索模块、提示词构建模块和模型生成模块组成。",
    ),
    DocumentChunk(
        doc_id="kb-002",
        text="在企业场景中，RAG 可以通过检索私有知识库来减少模型幻觉并提高可解释性。",
    ),
    DocumentChunk(
        doc_id="kb-003",
        text="会话记忆应该限制历史轮数，避免提示词无限增长导致成本和时延上升。",
    ),
    DocumentChunk(
        doc_id="kb-004",
        text="统一异常处理和结构化日志是生产级 AI 服务的基础要求。",
    ),
]


class RetrievalService:
    def __init__(self, retriever: RetrieverProtocol | None = None) -> None:
        self._retriever = retriever or TfidfRetriever(DEFAULT_KNOWLEDGE_BASE)

    def retrieve(self, query: str, top_k: int) -> list[RetrievalResult]:
        return self._retriever.retrieve(query=query, top_k=top_k)

