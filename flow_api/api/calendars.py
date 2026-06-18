"""Flow Calendars API — 캘린더 및 일정 관련 API 클래스."""

from __future__ import annotations

from typing import Any

from ..client import FlowClient
from ..models.calendars import CalendarEventCreateRequest, CalendarEventUpdateRequest

_CALENDARS_BASE = "/v1/calendars"
_EVENTS_BASE = f"{_CALENDARS_BASE}/events"


class CalendarsAPI:
    """캘린더 API.

    Args:
        client: FlowClient 인스턴스.
    """

    def __init__(self, client: FlowClient) -> None:
        self._client = client

    def get_calendars(self, user_id: str) -> dict[str, Any]:
        """사용자의 캘린더 목록을 조회합니다.

        Args:
            user_id: 캘린더를 조회할 사용자 ID.

        Returns:
            캘린더 목록 데이터.
        """
        return self._client.get(_CALENDARS_BASE, params={"userId": user_id})

    def get_default_calendar(self, user_id: str) -> dict[str, Any]:
        """사용자의 기본 캘린더 ID를 조회합니다.

        Args:
            user_id: 기본 캘린더를 조회할 사용자 ID.

        Returns:
            기본 캘린더 데이터.
        """
        return self._client.get(f"{_CALENDARS_BASE}/default", params={"userId": user_id})

    def search_subscribable_calendars(
        self,
        user_id: str,
        keyword: str | None = None,
    ) -> dict[str, Any]:
        """구독 가능한 캘린더를 검색합니다.

        Args:
            user_id: 검색 기준 사용자 ID.
            keyword: 검색 키워드 (선택).

        Returns:
            구독 가능 캘린더 목록 데이터.
        """
        params: dict[str, Any] = {"userId": user_id}
        if keyword is not None:
            params["keyword"] = keyword
        return self._client.get(f"{_CALENDARS_BASE}/subscribables", params=params)

    def get_calendar_events(
        self,
        user_id: str,
        calendar_id: str | None = None,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> dict[str, Any]:
        """일정 범위를 조회합니다.

        Args:
            user_id: 사용자 ID.
            calendar_id: 특정 캘린더 ID (선택).
            start_date: 조회 시작일 (선택, YYYY-MM-DD).
            end_date: 조회 종료일 (선택, YYYY-MM-DD).

        Returns:
            일정 목록 데이터.
        """
        params: dict[str, Any] = {"userId": user_id}
        if calendar_id is not None:
            params["calendarId"] = calendar_id
        if start_date is not None:
            params["startDate"] = start_date
        if end_date is not None:
            params["endDate"] = end_date
        return self._client.get(_EVENTS_BASE, params=params)

    def get_calendar_event(self, event_srno: str, user_id: str) -> dict[str, Any]:
        """일정 상세를 조회합니다.

        Args:
            event_srno: 일정 일련번호.
            user_id: 사용자 ID.

        Returns:
            일정 상세 데이터.
        """
        return self._client.get(
            f"{_EVENTS_BASE}/{event_srno}",
            params={"userId": user_id},
        )

    def create_calendar_event(
        self,
        request: CalendarEventCreateRequest,
    ) -> dict[str, Any]:
        """새 일정을 생성합니다.

        Args:
            request: 일정 생성 요청 데이터.

        Returns:
            생성된 일정 데이터.
        """
        return self._client.post(_EVENTS_BASE, json=request.to_dict())

    def update_calendar_event(
        self,
        event_srno: str,
        request: CalendarEventUpdateRequest,
    ) -> dict[str, Any]:
        """기존 일정을 수정합니다.

        Args:
            event_srno: 수정할 일정 일련번호.
            request: 일정 수정 요청 데이터.

        Returns:
            수정된 일정 데이터.
        """
        return self._client.patch(
            f"{_EVENTS_BASE}/{event_srno}",
            json=request.to_dict(),
        )

    def delete_calendar_event(self, event_srno: str, user_id: str) -> dict[str, Any]:
        """일정을 삭제합니다.

        Args:
            event_srno: 삭제할 일정 일련번호.
            user_id: 사용자 ID.

        Returns:
            삭제 결과 데이터.
        """
        return self._client.delete(
            f"{_EVENTS_BASE}/{event_srno}",
            params={"userId": user_id},
        )
