class ApplicationError(Exception):
    def __init__(
        self,
        code: str,
        message: str,
        details: str | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.details = details


class PermissionDeniedError(ApplicationError):
    """
    Permission denied error
    """

class NotFoundError(ApplicationError):
    """
    Not found error
    """


class ConflictError(ApplicationError):
    """
    Conflict error
    """

class UnauthorizedError(ApplicationError):
    """
    Unauthorized error
    """