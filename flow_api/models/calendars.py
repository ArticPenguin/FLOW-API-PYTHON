"""Flow Calendars API 요청 데이터 모델."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class CalendarEventCreateRequest:
    """일정 생성 요청.

    Attributes:
        user_id: 일정을 생성할 사용자 ID.
        calendar_id: 대상 캘린더 ID.
        title: 일정 제목.
        is_all_day: 종일 여부.
        start_date_time: 시작 일시 (ISO 8601).
        end_date_time: 종료 일시 (ISO 8601).
        memo: 메모 (선택).
        view_permission: 공개 범위 (선택).
    """

    user_id: str
    calendar_id: str
    title: str
    is_all_day: bool
    start_date_time: str
    end_date_time: str
    memo: str | None = None
    view_permission: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "userId": self.user_id,
            "calendarId": self.calendar_id,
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


@dataclass
class CalendarEventUpdateRequest:
    """일정 수정 요청. 수정할 필드만 포함합니다.

    Attributes:
        user_id: 일정 소유자 사용자 ID (필수).
        title: 일정 제목 (선택).
        is_all_day: 종일 여부 (선택).
        start_date_time: 시작 일시 (선택).
        end_date_time: 종료 일시 (선택).
        memo: 메모 (선택).
        view_permission: 공개 범위 (선택).
    """

    user_id: str
    title: str | None = None
    is_all_day: bool | None = None
    start_date_time: str | None = None
    end_date_time: str | None = None
    memo: str | None = None
    view_permission: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {"userId": self.user_id}
        if self.title is not None:
            data["title"] = self.title
        if self.is_all_day is not None:
            data["isAllDay"] = self.is_all_day
        if self.start_date_time is not None:
            data["startDateTime"] = self.start_date_time
        if self.end_date_time is not None:
            data["endDateTime"] = self.end_date_time
        if self.memo is not None:
            data["memo"] = self.memo
        if self.view_permission is not None:
            data["viewPermission"] = self.view_permission
        return data
