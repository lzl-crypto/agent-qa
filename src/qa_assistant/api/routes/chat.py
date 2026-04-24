from fastapi import APIRouter, Depends

from qa_assistant.api.deps import get_chat_service
from qa_assistant.schemas.chat import ChatRequest, ChatResponse, RetrieveRequest, RetrieveResponse
from qa_assistant.services.chat_service import ChatService

router = APIRouter(prefix="/v1", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(
    payload: ChatRequest,
    service: ChatService = Depends(get_chat_service),
) -> ChatResponse:
    return await service.chat(
        session_id=payload.session_id,
        query=payload.query,
        top_k=payload.top_k,
    )


@router.post("/retrieve", response_model=RetrieveResponse)
async def retrieve(
    payload: RetrieveRequest,
    service: ChatService = Depends(get_chat_service),
) -> RetrieveResponse:
    sources = service.build_retrieve_only(query=payload.query, top_k=payload.top_k)
    return RetrieveResponse(query=payload.query, sources=sources)

