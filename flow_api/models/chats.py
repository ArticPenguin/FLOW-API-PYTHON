"""Flow Chats API 요청 데이터 모델."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .common import FileAttachment


@dataclass
class ChatMessageRequest:
    """채팅방 메시지 전송 요청.

    Attributes:
        contents: 메시지 본문 (최대 10000자).
        files: 첨부 파일 목록 (선택).
    """

    contents: str
    files: list[FileAttachment] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {"contents": self.contents}
        if self.files:
            data["files"] = [f.to_dict() for f in self.files]
        return data


@dataclass
class ChatParticipantsRequest:
    """채팅방 참여자 초대 요청.

    Attributes:
        participant_ids: 초대할 참여자 ID 목록 (최소 1명).
    """

    participant_ids: list[str]

    def to_dict(self) -> dict[str, Any]:
        return {"participantIds": self.participant_ids}
