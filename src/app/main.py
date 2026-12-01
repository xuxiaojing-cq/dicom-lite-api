import uuid

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from src.app import models  # noqa: F401  启动时注册全部 ORM 模型
from src.app.api.v1.router import api_router
from src.app.core.config import settings
from src.app.core.exceptions import (
    DicomLiteError,
    DuplicateError,
    FileTooLargeError,
    InvalidDicomError,
    NotFoundError,
)
from src.app.core.logging import get_logger, setup_logging

setup_logging(debug=settings.debug)
logger = get_logger(__name__)

app = FastAPI(title=settings.app_name, version="0.1.0")

app.include_router(api_router)


STATUS_BY_ERROR = {
    NotFoundError: 404,
    DuplicateError: 409,
    FileTooLargeError: 413,
    InvalidDicomError: 422,
}


def error_response(request: Request, status: int, message: str) -> JSONResponse:
    rid = request.state.request_id
    return JSONResponse(
        status_code=status,
        content={"code": status, "message": message, "data": None, "request_id": rid},
        headers={"X-Request-ID": rid},
    )


@app.middleware("http")
async def attach_request_id(request: Request, call_next):
    request.state.request_id = str(uuid.uuid4())
    response = await call_next(request)
    response.headers["X-Request-ID"] = request.state.request_id
    return response


@app.exception_handler(DicomLiteError)
async def business_error_handler(request: Request, exc: DicomLiteError):
    return error_response(request, STATUS_BY_ERROR.get(type(exc), 400), str(exc))


@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    return error_response(request, 400, "invalid request parameters")


@app.exception_handler(HTTPException)
async def http_error_handler(request: Request, exc: HTTPException):
    return error_response(request, exc.status_code, str(exc.detail))


@app.exception_handler(NotImplementedError)
async def not_implemented_handler(request: Request, exc: NotImplementedError):
    # 骨架阶段专用，接口全部实现后删除
    return error_response(request, 501, "not implemented yet")


@app.exception_handler(Exception)
async def generic_handler(request: Request, exc: Exception):
    logger.error("unhandled error request_id=%s", request.state.request_id, exc_info=exc)
    return error_response(request, 500, "internal server error")
