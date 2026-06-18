"""Flow Projects API 요청 데이터 모델."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class ProjectCreateRequest:
    """프로젝트 생성 요청.

    Attributes:
        name: 프로젝트 이름 (최대 100자).
        description: 프로젝트 설명 (선택).
    """

    name: str
    description: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {"name": self.name}
        if self.description is not None:
            data["description"] = self.description
        return data


@dataclass
class ProjectParticipantsRequest:
    """프로젝트 참여자 추가 요청.

    Attributes:
        participant_ids: 초대할 참여자 ID 목록 (최소 1명).
    """

    participant_ids: list[str]

    def to_dict(self) -> dict[str, Any]:
        return {"participantIds": self.participant_ids}
