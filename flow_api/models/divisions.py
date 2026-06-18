"""Flow Divisions API 요청 데이터 모델."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class DivisionCreateRequest:
    """부서 생성 요청.

    Attributes:
        code: 부서 코드 (고유값, 최대 100자).
        name: 부서명 (최대 100자).
        parent_code: 상위 부서 코드 (선택 — 없으면 최상위 부서).
        order: 정렬 순서 (선택).
    """

    code: str
    name: str
    parent_code: str | None = None
    order: int | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {"code": self.code, "name": self.name}
        if self.parent_code is not None:
            data["parentCode"] = self.parent_code
        if self.order is not None:
            data["order"] = self.order
        return data


@dataclass
class DivisionBulkCreateRequest:
    """복수 부서 일괄 생성 요청.

    Attributes:
        divisions: 생성할 부서 목록 (최소 1개).
    """

    divisions: list[DivisionCreateRequest]

    def to_dict(self) -> dict[str, Any]:
        return {"divisions": [d.to_dict() for d in self.divisions]}


@dataclass
class DivisionUpdateRequest:
    """부서 정보 수정 요청. 수정할 필드만 포함합니다.

    Attributes:
        name: 부서명 (선택).
        parent_code: 상위 부서 코드 (선택).
        order: 정렬 순서 (선택).
    """

    name: str | None = None
    parent_code: str | None = None
    order: int | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {}
        if self.name is not None:
            data["name"] = self.name
        if self.parent_code is not None:
            data["parentCode"] = self.parent_code
        if self.order is not None:
            data["order"] = self.order
        return data


@dataclass
class DivisionBulkUpdateItem:
    """복수 부서 수정 시 개별 항목.

    Attributes:
        code: 수정 대상 부서 코드 (필수).
        name: 부서명 (선택).
        parent_code: 상위 부서 코드 (선택).
        order: 정렬 순서 (선택).
    """

    code: str
    name: str | None = None
    parent_code: str | None = None
    order: int | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {"code": self.code}
        if self.name is not None:
            data["name"] = self.name
        if self.parent_code is not None:
            data["parentCode"] = self.parent_code
        if self.order is not None:
            data["order"] = self.order
        return data


@dataclass
class DivisionBulkUpdateRequest:
    """복수 부서 일괄 수정 요청."""

    divisions: list[DivisionBulkUpdateItem]

    def to_dict(self) -> dict[str, Any]:
        return {"divisions": [d.to_dict() for d in self.divisions]}
