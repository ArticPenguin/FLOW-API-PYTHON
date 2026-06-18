"""Flow Bots API 요청 데이터 모델."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .common import FileAttachment


@dataclass
class BotNotificationRequest:
    """알림봇 메시지 전송 요청.

    Attributes:
        receiver_id: 수신자 ID (알파벳, 숫자, -, _, @, . 허용 / 최대 100자).
        title: 알림 제목 (최대 50자).
        contents: 알림 본문 (최대 8000자).
        url: 클릭 시 이동할 URL (선택, 최대 2000자).
    """

    receiver_id: str
    title: str
    contents: str
    url: str | None = None

    def to_dict(self) -> dict[str, Any]:
        """API 요청용 딕셔너리로 변환합니다."""
        data: dict[str, Any] = {
            "receiverId": self.receiver_id,
            "title": self.title,
            "contents": self.contents,
        }
        if self.url is not None:
            data["url"] = self.url
        return data


@dataclass
class BotNotificationBulkRequest:
    """다수 대상 알림봇 메시지 전송 요청.

    Attributes:
        receivers: 수신자 목록 (최소 1명, 최대 50명).
    """

    receivers: list[BotNotificationRequest]

    def to_dict(self) -> dict[str, Any]:
        return {"receivers": [r.to_dict() for r in self.receivers]}


@dataclass
class BotPostRequest:
    """알림봇 게시글 작성 요청.

    Attributes:
        project_id: 게시글을 작성할 프로젝트 ID (숫자, 최대 15자).
        title: 게시글 제목 (최대 200자).
        contents: 게시글 본문 (최대 10000자).
        files: 첨부 파일 목록 (선택).
    """

    project_id: str
    title: str
    contents: str
    files: list[FileAttachment] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "projectId": self.project_id,
            "title": self.title,
            "contents": self.contents,
        }
        if self.files:
            data["files"] = [f.to_dict() for f in self.files]
        return data


@dataclass
class BotTaskRequest:
    """알림봇 업무 작성 요청.

    Attributes:
        project_id: 프로젝트 ID (숫자, 최대 15자).
        title: 업무 제목 (최대 200자).
        contents: 업무 본문 (선택, 최대 10000자).
        files: 첨부 파일 목록 (선택).
    """

    project_id: str
    title: str
    contents: str | None = None
    files: list[FileAttachment] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "projectId": self.project_id,
            "title": self.title,
        }
        if self.contents is not None:
            data["contents"] = self.contents
        if self.files:
            data["files"] = [f.to_dict() for f in self.files]
        return data


@dataclass
class BotScheduleRequest:
    """알림봇 일정 작성 요청.

    Attributes:
        project_id: 프로젝트 ID.
        title: 일정 제목 (최대 200자).
        is_all_day: 종일 여부.
        start_date_time: 시작 일시 (ISO 8601).
        end_date_time: 종료 일시 (ISO 8601).
        memo: 메모 (선택).
        view_permission: 공개 범위 (선택).
    """

    project_id: str
    title: str
    is_all_day: bool
    start_date_time: str
    end_date_time: str
    memo: str | None = None
    view_permission: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "projectId": self.project_id,
            "title": self.title,
            "isAllDay": self.is_all_day,
            "startDateTime": self.start_date_time,
            "endDateTime": self.end_date_time,
        }
        if self.memo is not None:
            data["memo"] = self.memo
        if self.view_permission is not None:
            data["viewPermission"] = self.view_permission
        return data
