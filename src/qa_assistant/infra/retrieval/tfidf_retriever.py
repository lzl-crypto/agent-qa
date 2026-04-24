import math
import re
from collections import Counter

from qa_assistant.domain.models import DocumentChunk, RetrievalResult
from qa_assistant.domain.protocols import RetrieverProtocol


class TfidfRetriever(RetrieverProtocol):
    def __init__(self, documents: list[DocumentChunk]) -> None:
        self._documents = documents
        self._doc_tokens = [self._tokenize(doc.text) for doc in documents]
        self._idf = self._build_idf()
        self._doc_vectors = [self._build_vector(tokens) for tokens in self._doc_tokens]

    def retrieve(self, query: str, top_k: int) -> list[RetrievalResult]:
        if not query.strip():
            return []
        query_vec = self._build_vector(self._tokenize(query))
        scored: list[RetrievalResult] = []
        for doc, vec in zip(self._documents, self._doc_vectors, strict=True):
            score = self._cosine_similarity(query_vec, vec)
            if score > 0:
                snippet = doc.text[:240]
                scored.append(RetrievalResult(doc_id=doc.doc_id, score=score, snippet=snippet))
        scored.sort(key=lambda x: x.score, reverse=True)
        return scored[:top_k]

    @staticmethod
    def _tokenize(text: str) -> list[str]:
        return re.findall(r"[A-Za-z0-9\u4e00-\u9fff]+", text.lower())

    def _build_idf(self) -> dict[str, float]:
        doc_count = len(self._doc_tokens)
        df: Counter[str] = Counter()
        for tokens in self._doc_tokens:
            df.update(set(tokens))
        return {term: math.log((doc_count + 1) / (count + 1)) + 1.0 for term, count in df.items()}

    def _build_vector(self, tokens: list[str]) -> dict[str, float]:
        if not tokens:
            return {}
        tf = Counter(tokens)
        total = len(tokens)
        vec: dict[str, float] = {}
        for term, count in tf.items():
            idf = self._idf.get(term, 1.0)
            vec[term] = (count / total) * idf
        return vec

    @staticmethod
    def _cosine_similarity(a: dict[str, float], b: dict[str, float]) -> float:
        if not a or not b:
            return 0.0
        dot = sum(v * b.get(k, 0.0) for k, v in a.items())
        norm_a = math.sqrt(sum(v * v for v in a.values()))
        norm_b = math.sqrt(sum(v * v for v in b.values()))
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return dot / (norm_a * norm_b)

