"""Flow Divisions API — 부서(조직) 관련 API 클래스."""

from __future__ import annotations

from typing import Any

from ..client import FlowClient
from ..models.divisions import (
    DivisionBulkCreateRequest,
    DivisionBulkUpdateRequest,
    DivisionCreateRequest,
    DivisionUpdateRequest,
)

_DIVISIONS_BASE = "/v1/divisions"


class DivisionsAPI:
    """부서(조직) API.

    Args:
        client: FlowClient 인스턴스.
    """

    def __init__(self, client: FlowClient) -> None:
        self._client = client

    def get_divisions(
        self,
        keyword: str | None = None,
        cursor: str | None = None,
    ) -> dict[str, Any]:
        """부서 목록을 조회합니다.

        Args:
            keyword: 검색 키워드 (선택).
            cursor: 페이징 커서 (선택).

        Returns:
            부서 목록 데이터.
        """
        params: dict[str, Any] = {}
        if keyword is not None:
            params["keyword"] = keyword
        if cursor is not None:
            params["cursor"] = cursor
        return self._client.get(_DIVISIONS_BASE, params=params)

    def create_division(self, request: DivisionCreateRequest) -> dict[str, Any]:
        """단일 부서를 추가합니다.

        Args:
            request: 부서 생성 요청 데이터.

        Returns:
            생성된 부서 데이터.
        """
        return self._client.post(_DIVISIONS_BASE, json=request.to_dict())

    def create_divisions_bulk(
        self,
        request: DivisionBulkCreateRequest,
    ) -> dict[str, Any]:
        """복수의 부서를 일괄 추가합니다.

        Args:
            request: 다수 부서 생성 요청 데이터.

        Returns:
            생성 결과 데이터.
        """
        return self._client.post(f"{_DIVISIONS_BASE}/bulk", json=request.to_dict())

    def update_division(
        self,
        division_code: str,
        request: DivisionUpdateRequest,
    ) -> dict[str, Any]:
        """단일 부서 정보를 수정합니다.

        Args:
            division_code: 수정할 부서 코드.
            request: 부서 수정 요청 데이터.

        Returns:
            수정된 부서 데이터.
        """
        return self._client.patch(
            f"{_DIVISIONS_BASE}/{division_code}",
            json=request.to_dict(),
        )

    def update_divisions_bulk(
        self,
        request: DivisionBulkUpdateRequest,
    ) -> dict[str, Any]:
        """복수의 부서 정보를 일괄 수정합니다.

        Args:
            request: 다수 부서 수정 요청 데이터.

        Returns:
            수정 결과 데이터.
        """
        return self._client.patch(f"{_DIVISIONS_BASE}/bulk", json=request.to_dict())
