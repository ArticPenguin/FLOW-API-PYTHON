"""Flow Chats API — 채팅 관련 API 클래스."""

from __future__ import annotations

from typing import Any

from ..client import FlowClient
from ..models.chats import ChatMessageRequest, ChatParticipantsRequest

_CHATS_BASE = "/v1/chats"


class ChatsAPI:
    """채팅 API.

    Args:
        client: FlowClient 인스턴스.
    """

    def __init__(self, client: FlowClient) -> None:
        self._client = client

    def get_chat_rooms_by_participant(
        self,
        participant_id: str,
        cursor: str | None = None,
    ) -> dict[str, Any]:
        """참여자 ID 기준으로 참여 중인 채팅방 목록을 조회합니다.

        Args:
            participant_id: 참여자 ID (알파벳, 숫자, -, _, @, . 허용).
            cursor: 페이징 커서 (기본값 0).

        Returns:
            채팅방 목록 데이터.
        """
        params: dict[str, Any] = {}
        if cursor is not None:
            params["cursor"] = cursor
        return self._client.get(
            f"{_CHATS_BASE}/participants/{participant_id}",
            params=params,
        )

    def get_chat_room(self, room_id: str) -> dict[str, Any]:
        """채팅방 상세 정보를 조회합니다.

        Args:
            room_id: 채팅방 ID (숫자, 최대 15자).

        Returns:
            채팅방 상세 데이터.
        """
        return self._client.get(f"{_CHATS_BASE}/{room_id}")

    def send_message(
        self,
        room_id: str,
        request: ChatMessageRequest,
    ) -> dict[str, Any]:
        """채팅방에 메시지를 전송합니다.

        Args:
            room_id: 대상 채팅방 ID.
            request: 메시지 전송 요청 데이터.

        Returns:
            전송된 메시지 데이터.
        """
        return self._client.post(
            f"{_CHATS_BASE}/{room_id}/messages",
            json=request.to_dict(),
        )

    def invite_participants(
        self,
        room_id: str,
        request: ChatParticipantsRequest,
    ) -> dict[str, Any]:
        """채팅방에 참여자를 초대합니다.

        Args:
            room_id: 대상 채팅방 ID.
            request: 초대 요청 데이터.

        Returns:
            초대 결과 데이터.
        """
        return self._client.post(
            f"{_CHATS_BASE}/{room_id}/participants",
            json=request.to_dict(),
        )
