"""Flow Employees API — 사용자(구성원) 관련 API 클래스 (v1 / v2)."""

from __future__ import annotations

from typing import Any

from ..client import FlowClient
from ..models.employees import (
    EmployeeBulkCreateRequest,
    EmployeeBulkUpdateRequest,
    EmployeeCreateRequest,
    EmployeeUpdateRequest,
)

_EMPLOYEES_V1 = "/v1/employees"
_EMPLOYEES_V2 = "/v2/employees"


class EmployeesV1API:
    """사용자(구성원) API v1.

    조회, 생성, 수정 기능을 제공합니다.

    Args:
        client: FlowClient 인스턴스.
    """

    def __init__(self, client: FlowClient) -> None:
        self._client = client

    def get_employees(
        self,
        division_code: str | None = None,
        keyword: str | None = None,
        cursor: str | None = None,
    ) -> dict[str, Any]:
        """복수의 사용자(구성원)를 조회합니다.

        Args:
            division_code: 특정 부서 코드 필터 (선택).
            keyword: 이름/ID 검색 키워드 (선택).
            cursor: 페이징 커서 (선택).

        Returns:
            사용자 목록 데이터.
        """
        params: dict[str, Any] = {}
        if division_code is not None:
            params["divisionCode"] = division_code
        if keyword is not None:
            params["keyword"] = keyword
        if cursor is not None:
            params["cursor"] = cursor
        return self._client.get(_EMPLOYEES_V1, params=params)

    def get_employee(self, user_id: str) -> dict[str, Any]:
        """단일 사용자(구성원)를 조회합니다.

        Args:
            user_id: 조회할 사용자 ID.

        Returns:
            사용자 상세 데이터.
        """
        return self._client.get(f"{_EMPLOYEES_V1}/{user_id}")

    def create_employee(self, request: EmployeeCreateRequest) -> dict[str, Any]:
        """사용자(구성원)를 추가합니다.

        Args:
            request: 사용자 생성 요청 데이터.

        Returns:
            생성된 사용자 데이터.
        """
        return self._client.post(_EMPLOYEES_V1, json=request.to_dict())

    def create_employees_bulk(
        self,
        request: EmployeeBulkCreateRequest,
    ) -> dict[str, Any]:
        """복수의 사용자(구성원)를 일괄 추가합니다.

        Args:
            request: 다수 사용자 생성 요청 데이터.

        Returns:
            생성 결과 데이터.
        """
        return self._client.post(f"{_EMPLOYEES_V1}/bulk", json=request.to_dict())

    def update_employee(
        self,
        user_id: str,
        request: EmployeeUpdateRequest,
    ) -> dict[str, Any]:
        """단일 사용자 정보를 수정합니다.

        Args:
            user_id: 수정할 사용자 ID.
            request: 사용자 수정 요청 데이터.

        Returns:
            수정된 사용자 데이터.
        """
        return self._client.patch(
            f"{_EMPLOYEES_V1}/{user_id}",
            json=request.to_dict(),
        )

    def update_employees_bulk(
        self,
        request: EmployeeBulkUpdateRequest,
    ) -> dict[str, Any]:
        """복수의 사용자 정보를 일괄 수정합니다.

        Args:
            request: 다수 사용자 수정 요청 데이터.

        Returns:
            수정 결과 데이터.
        """
        return self._client.patch(f"{_EMPLOYEES_V1}/bulk", json=request.to_dict())


class EmployeesV2API:
    """사용자(구성원) API v2 (beta).

    조회 기능만 제공합니다.

    Args:
        client: FlowClient 인스턴스.
    """

    def __init__(self, client: FlowClient) -> None:
        self._client = client

    def get_employees(
        self,
        keyword: str | None = None,
        cursor: str | None = None,
    ) -> dict[str, Any]:
        """사용자(구성원) 목록을 조회합니다.

        Args:
            keyword: 검색 키워드 (선택).
            cursor: 페이징 커서 (선택).

        Returns:
            사용자 목록 데이터.
        """
        params: dict[str, Any] = {}
        if keyword is not None:
            params["keyword"] = keyword
        if cursor is not None:
            params["cursor"] = cursor
        return self._client.get(_EMPLOYEES_V2, params=params)

    def get_employee(self, user_id: str) -> dict[str, Any]:
        """단일 사용자(구성원)를 조회합니다.

        Args:
            user_id: 조회할 사용자 ID.

        Returns:
            사용자 상세 데이터.
        """
        return self._client.get(f"{_EMPLOYEES_V2}/{user_id}")
