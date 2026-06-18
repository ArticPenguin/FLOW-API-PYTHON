"""Flow Posts API 요청 데이터 모델."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .common import FileAttachment


@dataclass
class PostCreateRequest:
    """게시글 작성 요청.

    Attributes:
        title: 게시글 제목 (최대 200자).
        contents: 게시글 본문 (최대 10000자).
        files: 첨부 파일 목록 (선택).
    """

    title: str
    contents: str
    files: list[FileAttachment] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {"title": self.title, "contents": self.contents}
        if self.files:
            data["files"] = [f.to_dict() for f in self.files]
        return data


@dataclass
class TaskCreateRequest:
    """업무 작성 요청.

    Attributes:
        title: 업무 제목 (최대 200자).
        status_column_id: 상태 컬럼 ID.
        contents: 업무 내용 (선택).
        assignee_id: 담당자 ID (선택).
        start_date: 시작일 (선택, YYYY-MM-DD).
        end_date: 마감일 (선택, YYYY-MM-DD).
        priority: 우선순위 (선택).
    """

    title: str
    status_column_id: str
    contents: str | None = None
    assignee_id: str | None = None
    start_date: str | None = None
    end_date: str | None = None
    priority: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "title": self.title,
            "statusColumnId": self.status_column_id,
        }
        if self.contents is not None:
            data["contents"] = self.contents
        if self.assignee_id is not None:
            data["assigneeId"] = self.assignee_id
        if self.start_date is not None:
            data["startDate"] = self.start_date
        if self.end_date is not None:
            data["endDate"] = self.end_date
        if self.priority is not None:
            data["priority"] = self.priority
        return data


@dataclass
class ScheduleCreateRequest:
    """일정 작성 요청.

    Attributes:
        title: 일정 제목 (최대 200자).
        is_all_day: 종일 여부.
        start_date_time: 시작 일시 (ISO 8601).
        end_date_time: 종료 일시 (ISO 8601).
        memo: 메모 (선택).
    """

    title: str
    is_all_day: bool
    start_date_time: str
    end_date_time: str
    memo: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "title": self.title,
            "isAllDay": self.is_all_day,
            "startDateTime": self.start_date_time,
            "endDateTime": self.end_date_time,
        }
        if self.memo is not None:
            data["memo"] = self.memo
        return data


@dataclass
class TodoCreateRequest:
    """할일 작성 요청.

    Attributes:
        title: 할일 제목 (최대 200자).
        contents: 할일 내용 (선택).
    """

    title: str
    contents: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {"title": self.title}
        if self.contents is not None:
            data["contents"] = self.contents
        return data
