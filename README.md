# 智能问答助手（QA Assistant）

基于 FastAPI 的智能问答助手 MVP，支持:

- `/v1/chat` 问答接口
- `/v1/retrieve` 检索调试接口
- 本地 TF-IDF 检索（RAG-lite）
- 可替换 LLM Provider（`mock` / `openai`）
- 会话短记忆（内存）

## 1. 快速启动

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
copy .env.example .env
uvicorn qa_assistant.app:app --reload
```

访问:

- 健康检查: `GET http://127.0.0.1:8000/health`
- 接口文档: `GET http://127.0.0.1:8000/docs`
- 前端入口: `GET http://127.0.0.1:8000/`

## 2. 关键环境变量

- `LLM_PROVIDER=mock|openai`
- `OPENAI_API_KEY=...`（仅 openai 模式需要）
- `TOP_K=3`
- `MAX_HISTORY_TURNS=6`

## 3. 运行测试

```bash
pytest
```

## 4. 目录说明

核心代码位于 `src/qa_assistant/`，按 `api/core/domain/infra/services/schemas` 分层。  
项目强制规范见 `agents.md`，所有后续开发必须遵循该文档。
