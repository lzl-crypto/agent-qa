import httpx

from qa_assistant.core.errors import ProviderError
from qa_assistant.infra.llm.base import BaseLLMProvider


class OpenAIProvider(BaseLLMProvider):
    def __init__(self, api_key: str, base_url: str, model: str) -> None:
        self._api_key = api_key
        self._base_url = base_url.rstrip("/")
        self._model = model

    async def generate(self, messages: list[dict[str, str]], timeout_seconds: int) -> str:
        if not self._api_key:
            raise ProviderError("OPENAI_API_KEY is empty while provider=openai")
        headers = {"Authorization": f"Bearer {self._api_key}"}
        payload = {"model": self._model, "messages": messages, "temperature": 0.2}
        try:
            async with httpx.AsyncClient(timeout=timeout_seconds) as client:
                resp = await client.post(
                    f"{self._base_url}/chat/completions",
                    json=payload,
                    headers=headers,
                )
            if resp.status_code >= 400:
                raise ProviderError(f"OpenAI HTTP {resp.status_code}: {resp.text[:200]}")
            data = resp.json()
            content = data["choices"][0]["message"]["content"]
            return str(content)
        except ProviderError:
            raise
        except Exception as exc:
            raise ProviderError(f"OpenAI request failed: {exc}") from exc

