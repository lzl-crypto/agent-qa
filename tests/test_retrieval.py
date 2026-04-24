from qa_assistant.domain.models import DocumentChunk
from qa_assistant.infra.retrieval.tfidf_retriever import TfidfRetriever


def test_tfidf_retriever_should_return_relevant_doc() -> None:
    docs = [
        DocumentChunk(doc_id="a", text="python web fastapi"),
        DocumentChunk(doc_id="b", text="java spring cloud"),
    ]
    retriever = TfidfRetriever(documents=docs)
    results = retriever.retrieve(query="fastapi project", top_k=1)
    assert results
    assert results[0].doc_id == "a"

