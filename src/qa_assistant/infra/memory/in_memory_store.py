from collections import defaultdict, deque
from datetime import datetime, timezone
from threading import Lock

from qa_assistant.domain.models import ConversationTurn
from qa_assistant.domain.protocols import MemoryStoreProtocol


class InMemoryConversationStore(MemoryStoreProtocol):
    def __init__(self, max_history_turns: int) -> None:
        self._store: dict[str, deque[ConversationTurn]] = defaultdict(
            lambda: deque(maxlen=max_history_turns * 2)
        )
        self._lock = Lock()

    def get_history(self, session_id: str) -> list[ConversationTurn]:
        with self._lock:
            turns = list(self._store[session_id])
        return turns

    def append_turn(self, session_id: str, role: str, content: str) -> None:
        with self._lock:
            self._store[session_id].append(
                ConversationTurn(role=role, content=content, timestamp=datetime.now(timezone.utc))
            )
