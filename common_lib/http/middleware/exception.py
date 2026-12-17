from typing import Callable, Any

from fastapi import Request, Response
from fastapi.responses import JSONResponse

from ...exc import ApplicationError, NotFoundError, ConflictError, PermissionDeniedError, UnauthorizedError


status_codes = (
    (NotFoundError, 404),
    (ConflictError, 409),
    (PermissionDeniedError, 403),
    (UnauthorizedError, 401),
)

def _error_status_code(
    exception: ApplicationError,
) -> int:
    for exc, code in status_codes:
        if isinstance(exception, exc):
            return code
    return 500


async def application_error_handler(
        request: Request,
        exc: Exception,
) -> Response:
    if isinstance(exc, ApplicationError):
        status_code = _error_status_code(exc)
        if status_code != 500:
            return JSONResponse(
                status_code=_error_status_code(exc),
                content={
                    "code": exc.code,
                    "message": exc.message,
                    "details": exc.details,
                },
            )
    return JSONResponse(
        status_code=500,
        content={
            "code": "internal_error",
            "message": "Internal Server Error",
        }
    )