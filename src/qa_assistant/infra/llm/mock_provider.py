from qa_assistant.infra.llm.base import BaseLLMProvider


class MockProvider(BaseLLMProvider):
    async def generate(self, messages: list[dict[str, str]], timeout_seconds: int) -> str:
        user_messages = [m["content"] for m in messages if m.get("role") == "user"]
        context_messages = [m["content"] for m in messages if m.get("role") == "system"]
        question = user_messages[-1] if user_messages else ""
        context_preview = context_messages[-1][:180] if context_messages else ""
        return (
            f"这是基于检索上下文生成的模拟回答。\n"
            f"问题: {question}\n"
            f"参考上下文摘要: {context_preview}\n"
            "如需更强效果，可配置真实 LLM Provider。"
        )

