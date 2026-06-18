"""Flow Chats API 예시 스크립트.

[기능 설명]
    플로우 채팅방을 조회하고 메시지 전송 및 참여자 초대를 수행합니다.
    알림 메시지 자동 발송, 외부 시스템 이벤트를 채팅방에 중계할 때 활용합니다.

[필수 환경변수]
    FLOW_API_KEY      : Flow API 인증 키
    FLOW_USER_ID      : 채팅방 목록 조회 시 사용할 참여자 ID (이메일 형식)
    FLOW_CHAT_ROOM_ID : 메시지 전송·참여자 초대 시 사용할 채팅방 ID (숫자)
                        먼저 get_chat_rooms_by_participant() 를 실행해 채팅방 ID 를 확인하세요.

[옵션 환경변수]
    없음 — 위 필수 항목만 설정하면 모든 예시 실행 가능

[권장 실행 순서]
    1. get_chat_rooms_by_participant()  FLOW_CHAT_ROOM_ID 확인
    2. get_chat_room()                  채팅방 상세 확인
    3. send_message()                   메시지 전송
    4. invite_participants()            참여자 초대
"""

import json

from flow_api import FlowClient
from flow_api.api.chats import ChatsAPI
from flow_api.config import CHAT_ROOM_ID, USER_ID
from flow_api.models.chats import ChatMessageRequest, ChatParticipantsRequest

# 클라이언트 초기화 — FLOW_API_KEY 환경변수를 자동으로 읽어 인증 헤더에 설정
client = FlowClient()
api = ChatsAPI(client)


def example_get_chat_rooms() -> None:
    """참여 중인 채팅방 목록 조회.

    FLOW_USER_ID 가 참여 중인 모든 채팅방을 반환합니다. (page size: 100)
    FLOW_CHAT_ROOM_ID 설정 전 이 함수를 먼저 실행해 채팅방 ID 를 확인하세요.
    필요 환경변수: FLOW_USER_ID (필수)
    """
    print("\n=== 참여 중인 채팅방 조회 ===")
    result = api.get_chat_rooms_by_participant(USER_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_chat_rooms_paged() -> None:
    """채팅방 목록 페이지네이션.

    cursor 값으로 다음 페이지를 조회합니다.
    필요 환경변수: FLOW_USER_ID (필수)
    """
    print("\n=== 채팅방 조회 (2페이지) ===")
    result = api.get_chat_rooms_by_participant(USER_ID, cursor="100")
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_chat_room() -> None:
    """채팅방 상세 정보 조회.

    필요 환경변수: FLOW_CHAT_ROOM_ID (필수)
    """
    print("\n=== 채팅방 상세 조회 ===")
    result = api.get_chat_room(CHAT_ROOM_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_send_message() -> None:
    """채팅방에 메시지 전송.

    files 파라미터로 Base64 인코딩된 파일 첨부도 가능합니다.
    필요 환경변수: FLOW_CHAT_ROOM_ID (필수)
    """
    print("\n=== 채팅 메시지 전송 ===")
    request = ChatMessageRequest(contents="안녕하세요! 자동화 메시지입니다.")
    result = api.send_message(CHAT_ROOM_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_invite_participants() -> None:
    """채팅방에 참여자 초대.

    이미 참여 중인 사용자는 무시됩니다.
    필요 환경변수: FLOW_CHAT_ROOM_ID (필수)
    """
    print("\n=== 채팅방 참여자 초대 ===")
    request = ChatParticipantsRequest(
        participant_ids=["newuser1@your-domain.com", "newuser2@your-domain.com"]
    )
    result = api.invite_participants(CHAT_ROOM_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    # get_chat_rooms 는 FLOW_USER_ID 만 있으면 바로 실행 가능
    example_get_chat_rooms()
    # example_get_chat_rooms_paged()
    # example_get_chat_room()          # FLOW_CHAT_ROOM_ID 필요
    # example_send_message()           # FLOW_CHAT_ROOM_ID 필요
    # example_invite_participants()    # FLOW_CHAT_ROOM_ID 필요
