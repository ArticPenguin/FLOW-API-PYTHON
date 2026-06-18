"""Flow Bots API — 알림봇 관련 API 클래스."""

from __future__ import annotations

from typing import Any

from ..client import FlowClient
from ..models.bots import (
    BotNotificationBulkRequest,
    BotNotificationRequest,
    BotPostRequest,
    BotScheduleRequest,
    BotTaskRequest,
)

# API 경로 상수
_BOTS_BASE = "/v1/bots"


class BotsAPI:
    """알림봇 API.

    Args:
        client: FlowClient 인스턴스.

    Example:
        >>> from flow_api import FlowClient
        >>> from flow_api.api.bots import BotsAPI
        >>> api = BotsAPI(FlowClient())
        >>> bots = api.get_bots()
    """

    def __init__(self, client: FlowClient) -> None:
        self._client = client

    def get_bots(self) -> dict[str, Any]:
        """이용기관에서 사용 가능한 알림봇 목록을 조회합니다.

        Returns:
            알림봇 목록 데이터.
        """
        return self._client.get(_BOTS_BASE)

    def send_notification(
        self,
        bot_id: str,
        request: BotNotificationRequest,
    ) -> dict[str, Any]:
        """알림봇으로 단일 수신자에게 메시지를 전송합니다.

        Args:
            bot_id: 알림봇 ID (이메일 형식).
            request: 알림 메시지 요청 데이터.

        Returns:
            전송 결과 데이터.
        """
        path = f"{_BOTS_BASE}/{bot_id}/notifications"
        return self._client.post(path, json=request.to_dict())

    def send_notification_bulk(
        self,
        bot_id: str,
        request: BotNotificationBulkRequest,
    ) -> dict[str, Any]:
        """알림봇으로 다수 수신자에게 일괄 메시지를 전송합니다.

        Args:
            bot_id: 알림봇 ID (이메일 형식).
            request: 다수 알림 메시지 요청 데이터 (최대 50명).

        Returns:
            전송 결과 데이터.
        """
        path = f"{_BOTS_BASE}/{bot_id}/notifications/bulk"
        return self._client.post(path, json=request.to_dict())

    def create_post(
        self,
        bot_id: str,
        request: BotPostRequest,
    ) -> dict[str, Any]:
        """알림봇으로 프로젝트에 게시글을 작성합니다.

        Args:
            bot_id: 알림봇 ID (이메일 형식).
            request: 게시글 작성 요청 데이터.

        Returns:
            작성된 게시글 데이터.
        """
        path = f"{_BOTS_BASE}/{bot_id}/posts"
        return self._client.post(path, json=request.to_dict())

    def create_task(
        self,
        bot_id: str,
        request: BotTaskRequest,
    ) -> dict[str, Any]:
        """알림봇으로 프로젝트에 업무를 작성합니다.

        Args:
            bot_id: 알림봇 ID (이메일 형식).
            request: 업무 작성 요청 데이터.

        Returns:
            작성된 업무 데이터.
        """
        path = f"{_BOTS_BASE}/{bot_id}/tasks"
        return self._client.post(path, json=request.to_dict())

    def create_schedule(
        self,
        bot_id: str,
        request: BotScheduleRequest,
    ) -> dict[str, Any]:
        """알림봇으로 프로젝트에 일정을 작성합니다.

        Args:
            bot_id: 알림봇 ID (이메일 형식).
            request: 일정 작성 요청 데이터.

        Returns:
            작성된 일정 데이터.
        """
        path = f"{_BOTS_BASE}/{bot_id}/schedules"
        return self._client.post(path, json=request.to_dict())
