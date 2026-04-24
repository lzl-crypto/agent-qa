from qa_assistant.domain.protocols import LLMProviderProtocol


class BaseLLMProvider(LLMProviderProtocol):
    async def generate(self, messages: list[dict[str, str]], timeout_seconds: int) -> str:
        raise NotImplementedError

