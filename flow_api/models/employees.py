"""Flow Employees API 요청 데이터 모델 (v1 / v2)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class EmployeeCreateRequest:
    """사용자(구성원) 생성 요청.

    Attributes:
        user_id: 사용자 ID (이메일 형식, 최대 100자).
        name: 사용자 이름 (최대 50자).
        email: 이메일 주소 (선택).
        division_code: 소속 부서 코드 (선택).
        position: 직위 (선택).
        job_title: 직책 (선택).
        phone: 전화번호 (선택).
    """

    user_id: str
    name: str
    email: str | None = None
    division_code: str | None = None
    position: str | None = None
    job_title: str | None = None
    phone: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {"userId": self.user_id, "name": self.name}
        if self.email is not None:
            data["email"] = self.email
        if self.division_code is not None:
            data["divisionCode"] = self.division_code
        if self.position is not None:
            data["position"] = self.position
        if self.job_title is not None:
            data["jobTitle"] = self.job_title
        if self.phone is not None:
            data["phone"] = self.phone
        return data


@dataclass
class EmployeeBulkCreateRequest:
    """복수 사용자 일괄 생성 요청.

    Attributes:
        employees: 생성할 사용자 목록.
    """

    employees: list[EmployeeCreateRequest]

    def to_dict(self) -> dict[str, Any]:
        return {"employees": [e.to_dict() for e in self.employees]}


@dataclass
class EmployeeUpdateRequest:
    """사용자 정보 수정 요청. 수정할 필드만 포함합니다.

    Attributes:
        name: 이름 (선택).
        email: 이메일 (선택).
        division_code: 부서 코드 (선택).
        position: 직위 (선택).
        job_title: 직책 (선택).
        phone: 전화번호 (선택).
    """

    name: str | None = None
    email: str | None = None
    division_code: str | None = None
    position: str | None = None
    job_title: str | None = None
    phone: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {}
        if self.name is not None:
            data["name"] = self.name
        if self.email is not None:
            data["email"] = self.email
        if self.division_code is not None:
            data["divisionCode"] = self.division_code
        if self.position is not None:
            data["position"] = self.position
        if self.job_title is not None:
            data["jobTitle"] = self.job_title
        if self.phone is not None:
            data["phone"] = self.phone
        return data


@dataclass
class EmployeeBulkUpdateItem:
    """복수 사용자 수정 시 개별 항목.

    Attributes:
        user_id: 수정 대상 사용자 ID (필수).
    """

    user_id: str
    name: str | None = None
    email: str | None = None
    division_code: str | None = None
    position: str | None = None
    job_title: str | None = None
    phone: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {"userId": self.user_id}
        if self.name is not None:
            data["name"] = self.name
        if self.email is not None:
            data["email"] = self.email
        if self.division_code is not None:
            data["divisionCode"] = self.division_code
        if self.position is not None:
            data["position"] = self.position
        if self.job_title is not None:
            data["jobTitle"] = self.job_title
        if self.phone is not None:
            data["phone"] = self.phone
        return data


@dataclass
class EmployeeBulkUpdateRequest:
    """복수 사용자 일괄 수정 요청."""

    employees: list[EmployeeBulkUpdateItem]

    def to_dict(self) -> dict[str, Any]:
        return {"employees": [e.to_dict() for e in self.employees]}
