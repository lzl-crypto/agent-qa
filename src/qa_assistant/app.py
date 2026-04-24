import logging
import uuid
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse

from qa_assistant.api.routes.chat import router as chat_router
from qa_assistant.api.routes.health import router as health_router
from qa_assistant.core.config import get_settings
from qa_assistant.core.errors import DomainError
from qa_assistant.core.logging import configure_logging

settings = get_settings()
configure_logging(settings.log_level)
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.app_name, version="0.1.0")
app.include_router(health_router)
app.include_router(chat_router)
WEB_INDEX = Path(__file__).resolve().parent / "web" / "index.html"


@app.get("/")
async def web_index() -> FileResponse:
    return FileResponse(WEB_INDEX)


@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
    request.state.request_id = request_id
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response


@app.exception_handler(DomainError)
async def handle_domain_error(request: Request, exc: DomainError) -> JSONResponse:
    request_id = getattr(request.state, "request_id", None)
    logger.exception("domain error: %s", exc)
    return JSONResponse(
        status_code=400,
        content={"code": exc.code, "message": str(exc), "request_id": request_id},
    )


@app.exception_handler(RequestValidationError)
async def handle_validation_error(request: Request, exc: RequestValidationError) -> JSONResponse:
    request_id = getattr(request.state, "request_id", None)
    return JSONResponse(
        status_code=422,
        content={"code": "request_validation_error", "message": str(exc), "request_id": request_id},
    )


@app.exception_handler(Exception)
async def handle_unexpected_error(request: Request, exc: Exception) -> JSONResponse:
    request_id = getattr(request.state, "request_id", None)
    logger.exception("unexpected error: %s", exc)
    return JSONResponse(
        status_code=500,
        content={"code": "internal_error", "message": "Internal server error", "request_id": request_id},
    )
