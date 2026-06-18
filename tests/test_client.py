"""FlowClient 단위 테스트."""

from __future__ import annotations

from unittest.mock import MagicMock, patch

import pytest
import requests

from flow_api.client import FlowClient
from flow_api.exceptions import (
    FlowAPIError,
    FlowAuthenticationError,
    FlowForbiddenError,
    FlowNotFoundError,
    FlowRateLimitError,
    FlowServerError,
    FlowValidationError,
)


# ── 픽스처 ────────────────────────────────────────────────────────────────────

@pytest.fixture
def client() -> FlowClient:
    """테스트용 FlowClient (더미 API 키 사용)."""
    return FlowClient(api_key="test-api-key")


def _make_response(
    body: dict,
    status_code: int = 200,
) -> MagicMock:
    """requests.Response 목 객체를 생성합니다."""
    resp = MagicMock(spec=requests.Response)
    resp.status_code = status_code
    resp.json.return_value = body
    return resp


# ── _parse_error 테스트 ───────────────────────────────────────────────────────

@pytest.mark.parametrize(
    "code, expected_exc",
    [
        (400, FlowValidationError),
        (401, FlowAuthenticationError),
        (403, FlowForbiddenError),
        (404, FlowNotFoundError),
        (429, FlowRateLimitError),
        (500, FlowServerError),
        (503, FlowServerError),
        (422, FlowAPIError),  # 매핑에 없는 코드는 기본 예외
    ],
)
def test_parse_error_exception_type(code: int, expected_exc: type) -> None:
    """HTTP 상태 코드별로 올바른 예외 타입이 반환되어야 합니다."""
    body = {
        "response": {
            "success": False,
            "code": code,
            "error": {"code": "ERR", "message": "오류"},
        }
    }
    exc = FlowClient._parse_error(body, code)
    assert isinstance(exc, expected_exc)


def test_parse_error_message_fallback() -> None:
    """error.message가 없을 때 response.message로 fallback 되어야 합니다."""
    body = {
        "response": {
            "success": False,
            "code": 400,
            "message": "대체 메시지",
            "error": {"code": "ERR"},
        }
    }
    exc = FlowClient._parse_error(body, 400)
    assert str(exc) == "대체 메시지"


# ── _handle_response 테스트 ───────────────────────────────────────────────────

def test_handle_response_success(client: FlowClient) -> None:
    """success=True 응답에서 data 필드를 반환해야 합니다."""
    resp = _make_response({
        "response": {
            "success": True,
            "data": {"id": "123", "name": "테스트"},
        }
    })
    result = client._handle_response(resp)
    assert result == {"id": "123", "name": "테스트"}


def test_handle_response_success_no_data(client: FlowClient) -> None:
    """data 필드가 없을 때 빈 딕셔너리를 반환해야 합니다."""
    resp = _make_response({
        "response": {"success": True}
    })
    result = client._handle_response(resp)
    assert result == {}


def test_handle_response_failure_raises(client: FlowClient) -> None:
    """success=False 응답에서 FlowAPIError를 발생시켜야 합니다."""
    resp = _make_response({
        "response": {
            "success": False,
            "code": 401,
            "error": {"code": "UNAUTHORIZED", "message": "인증 실패"},
        }
    }, status_code=401)
    with pytest.raises(FlowAuthenticationError) as exc_info:
        client._handle_response(resp)
    assert "인증 실패" in str(exc_info.value)


def test_handle_response_invalid_json(client: FlowClient) -> None:
    """JSON 파싱 실패 시 raise_for_status가 호출되어야 합니다."""
    resp = MagicMock(spec=requests.Response)
    resp.json.side_effect = ValueError("JSON 파싱 실패")
    resp.raise_for_status.return_value = None
    result = client._handle_response(resp)
    resp.raise_for_status.assert_called_once()
    assert result == {}


# ── _filter_params 테스트 ─────────────────────────────────────────────────────

def test_filter_params_removes_none(client: FlowClient) -> None:
    """None 값 파라미터는 제거되어야 합니다."""
    result = client._filter_params({"a": "1", "b": None, "c": "3"})
    assert result == {"a": "1", "c": "3"}


def test_filter_params_all_none_returns_none(client: FlowClient) -> None:
    """모든 값이 None이면 None을 반환해야 합니다."""
    result = client._filter_params({"a": None, "b": None})
    assert result is None


def test_filter_params_empty_returns_none(client: FlowClient) -> None:
    """빈 딕셔너리는 None을 반환해야 합니다."""
    assert client._filter_params({}) is None
    assert client._filter_params(None) is None


# ── 네트워크 오류 처리 테스트 ─────────────────────────────────────────────────

def test_get_connection_error_raises_server_error(client: FlowClient) -> None:
    """연결 오류 시 FlowServerError를 발생시켜야 합니다."""
    with patch.object(client._session, "get", side_effect=requests.exceptions.ConnectionError):
        with pytest.raises(FlowServerError):
            client.get("/v1/test")


def test_post_timeout_raises_server_error(client: FlowClient) -> None:
    """타임아웃 시 FlowServerError를 발생시켜야 합니다."""
    with patch.object(client._session, "post", side_effect=requests.exceptions.Timeout):
        with pytest.raises(FlowServerError):
            client.post("/v1/test", json={"key": "value"})


# ── HTTP 메서드별 호출 검증 ───────────────────────────────────────────────────

def test_get_passes_filtered_params(client: FlowClient) -> None:
    """GET 요청 시 None 파라미터가 제거된 채로 전달되어야 합니다."""
    success_body = {"response": {"success": True, "data": {}}}
    with patch.object(client._session, "get", return_value=_make_response(success_body)) as mock_get:
        client.get("/v1/test", params={"a": "1", "b": None})
        _, kwargs = mock_get.call_args
        assert kwargs["params"] == {"a": "1"}


def test_delete_passes_filtered_params(client: FlowClient) -> None:
    """DELETE 요청 시 None 파라미터가 제거된 채로 전달되어야 합니다."""
    success_body = {"response": {"success": True, "data": {}}}
    with patch.object(client._session, "delete", return_value=_make_response(success_body)) as mock_del:
        client.delete("/v1/test", params={"userId": "abc", "extra": None})
        _, kwargs = mock_del.call_args
        assert kwargs["params"] == {"userId": "abc"}
