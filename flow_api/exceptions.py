"""Flow Open API 커스텀 예외 모듈."""

from __future__ import annotations


class FlowAPIError(Exception):
    """Flow API 요청 실패 시 발생하는 기본 예외.

    모든 Flow API 예외의 공통 기반 클래스입니다.
    `except FlowAPIError` 하나로 모든 API 오류를 포착할 수 있습니다.

    Attributes:
        code: HTTP 상태 코드 또는 API 응답 코드.
        error_code: API 응답의 에러 코드 문자열 (예: "INVALID_PARAMETER").
    """

    def __init__(
        self,
        message: str,
        code: int | None = None,
        error_code: str | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.error_code = error_code

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"message={str(self)!r}, "
            f"code={self.code}, "
            f"error_code={self.error_code!r})"
        )


class FlowAuthenticationError(FlowAPIError):
    """인증 실패 (HTTP 401) — API 키가 유효하지 않거나 누락됨."""


class FlowForbiddenError(FlowAPIError):
    """접근 권한 없음 (HTTP 403)."""


class FlowNotFoundError(FlowAPIError):
    """요청한 리소스를 찾을 수 없음 (HTTP 404)."""


class FlowValidationError(FlowAPIError):
    """요청 파라미터 유효성 오류 (HTTP 400)."""


class FlowRateLimitError(FlowAPIError):
    """API 호출 한도 초과 (HTTP 429)."""


class FlowServerError(FlowAPIError):
    """서버 내부 오류 (HTTP 5xx) 또는 네트워크 오류."""
