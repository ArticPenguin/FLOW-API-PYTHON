"""Flow Open API 기본 HTTP 클라이언트 모듈."""

from __future__ import annotations

from typing import Any

import requests
from requests.exceptions import ConnectionError, RequestException, Timeout

from .config import API_KEY, API_KEY_HEADER, BASE_URL, DEFAULT_CONTENT_TYPE
from .exceptions import (
    FlowAPIError,
    FlowAuthenticationError,
    FlowForbiddenError,
    FlowNotFoundError,
    FlowRateLimitError,
    FlowServerError,
    FlowValidationError,
)

# HTTP 상태 코드 → 예외 클래스 매핑
_HTTP_EXCEPTION_MAP: dict[int, type[FlowAPIError]] = {
    400: FlowValidationError,
    401: FlowAuthenticationError,
    403: FlowForbiddenError,
    404: FlowNotFoundError,
    429: FlowRateLimitError,
}


class FlowClient:
    """Flow Open API HTTP 클라이언트.

    모든 API 요청에 공통으로 사용되는 기본 클라이언트입니다.
    인증 헤더 설정, 응답 파싱, 에러 변환을 처리합니다.

    Args:
        api_key: Flow API 키. 미전달 시 환경변수 FLOW_API_KEY 사용.
        base_url: API 기본 URL. 기본값은 config.BASE_URL.
        timeout: 요청 타임아웃(초). 기본값 30초.

    Example:
        >>> client = FlowClient()
        >>> data = client.get("/v1/bots")
    """

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str = BASE_URL,
        timeout: float = 30.0,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout
        self._session = requests.Session()
        self._session.headers.update(
            {
                "Content-Type": DEFAULT_CONTENT_TYPE,
                API_KEY_HEADER: api_key or API_KEY,
            }
        )

    # ── 응답 처리 ────────────────────────────────────────────────────────────

    @staticmethod
    def _parse_error(resp_body: dict[str, Any], http_status: int) -> FlowAPIError:
        """API 오류 응답을 적절한 예외로 변환합니다."""
        response = resp_body.get("response", {})
        error = response.get("error", {})
        code: int = response.get("code", http_status)
        error_code: str = error.get("code", "UNKNOWN_ERROR")
        message: str = error.get("message") or response.get("message", "알 수 없는 오류")

        exc_class = _HTTP_EXCEPTION_MAP.get(
            code,
            FlowServerError if code >= 500 else FlowAPIError,
        )
        return exc_class(message, code, error_code)

    def _handle_response(self, response: requests.Response) -> dict[str, Any]:
        """HTTP 응답을 파싱하고 실패 시 예외를 발생시킵니다.

        Returns:
            응답 내 data 필드 (없으면 빈 딕셔너리).

        Raises:
            FlowAPIError: success가 false이거나 HTTP 오류 코드 반환 시.
        """
        try:
            body: dict[str, Any] = response.json()
        except ValueError:
            # JSON 파싱 불가 — HTTP 상태로 판단
            response.raise_for_status()
            return {}

        resp = body.get("response", {})
        if not resp.get("success", False):
            raise self._parse_error(body, response.status_code)

        return resp.get("data", {})

    def _filter_params(self, params: dict[str, Any] | None) -> dict[str, Any] | None:
        """None 값 쿼리 파라미터를 제거합니다. 빈 딕셔너리는 None으로 반환합니다."""
        if not params:
            return None
        filtered = {k: v for k, v in params.items() if v is not None}
        return filtered or None

    # ── HTTP 메서드 래퍼 ──────────────────────────────────────────────────────

    def get(
        self,
        path: str,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """GET 요청을 전송합니다.

        Args:
            path: API 경로 (예: "/v1/bots").
            params: 쿼리 파라미터. None 값 키는 자동으로 제외됩니다.

        Raises:
            FlowAPIError: API 오류 또는 네트워크 오류 시.
        """
        url = f"{self._base_url}{path}"
        try:
            response = self._session.get(
                url,
                params=self._filter_params(params),
                timeout=self._timeout,
            )
        except (ConnectionError, Timeout) as exc:
            raise FlowServerError(f"네트워크 오류: {exc}") from exc
        except RequestException as exc:
            raise FlowAPIError(f"요청 실패: {exc}") from exc
        return self._handle_response(response)

    def post(
        self,
        path: str,
        json: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """POST 요청을 전송합니다.

        Args:
            path: API 경로.
            json: 요청 본문 (JSON 직렬화).

        Raises:
            FlowAPIError: API 오류 또는 네트워크 오류 시.
        """
        url = f"{self._base_url}{path}"
        try:
            response = self._session.post(url, json=json, timeout=self._timeout)
        except (ConnectionError, Timeout) as exc:
            raise FlowServerError(f"네트워크 오류: {exc}") from exc
        except RequestException as exc:
            raise FlowAPIError(f"요청 실패: {exc}") from exc
        return self._handle_response(response)

    def patch(
        self,
        path: str,
        json: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """PATCH 요청을 전송합니다.

        Args:
            path: API 경로.
            json: 요청 본문 (JSON 직렬화).

        Raises:
            FlowAPIError: API 오류 또는 네트워크 오류 시.
        """
        url = f"{self._base_url}{path}"
        try:
            response = self._session.patch(url, json=json, timeout=self._timeout)
        except (ConnectionError, Timeout) as exc:
            raise FlowServerError(f"네트워크 오류: {exc}") from exc
        except RequestException as exc:
            raise FlowAPIError(f"요청 실패: {exc}") from exc
        return self._handle_response(response)

    def delete(
        self,
        path: str,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """DELETE 요청을 전송합니다.

        Args:
            path: API 경로.
            params: 쿼리 파라미터. None 값 키는 자동으로 제외됩니다.

        Raises:
            FlowAPIError: API 오류 또는 네트워크 오류 시.
        """
        url = f"{self._base_url}{path}"
        try:
            response = self._session.delete(
                url,
                params=self._filter_params(params),
                timeout=self._timeout,
            )
        except (ConnectionError, Timeout) as exc:
            raise FlowServerError(f"네트워크 오류: {exc}") from exc
        except RequestException as exc:
            raise FlowAPIError(f"요청 실패: {exc}") from exc
        return self._handle_response(response)
