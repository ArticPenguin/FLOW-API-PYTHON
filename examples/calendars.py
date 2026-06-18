"""Flow Calendars API 예시 스크립트.

[기능 설명]
    플로우 사용자의 캘린더를 조회하고, 일정을 생성·수정·삭제합니다.
    HR 시스템·외부 캘린더와 연동하거나 일정을 자동 등록할 때 활용합니다.

[필수 환경변수]
    FLOW_API_KEY : Flow API 인증 키
    FLOW_USER_ID : 캘린더를 조회할 사용자 ID (이메일 형식)
                   대부분의 캘린더 API 가 userId 를 필수로 요구합니다.

[옵션 환경변수]
    FLOW_CALENDAR_ID : 일정 생성 시 사용할 캘린더 ID
                       먼저 get_calendars() 를 실행해 캘린더 ID 를 확인하세요.
    FLOW_EVENT_SRNO  : 일정 수정·삭제 시 필요한 일정 일련번호
                       get_calendar_events() 응답에서 확인할 수 있습니다.

[권장 실행 순서]
    1. get_calendars()           FLOW_CALENDAR_ID 확인
    2. get_calendar_events()     FLOW_EVENT_SRNO 확인
    3. create_calendar_event()   일정 생성
    4. update_calendar_event()   일정 수정
    5. delete_calendar_event()   일정 삭제
"""

import json

from flow_api import FlowClient
from flow_api.api.calendars import CalendarsAPI
from flow_api.config import CALENDAR_ID, EVENT_SRNO, USER_ID
from flow_api.models.calendars import CalendarEventCreateRequest, CalendarEventUpdateRequest

# 클라이언트 초기화 — FLOW_API_KEY 환경변수를 자동으로 읽어 인증 헤더에 설정
client = FlowClient()
api = CalendarsAPI(client)


def example_get_calendars() -> None:
    """사용자 캘린더 목록 조회.

    FLOW_USER_ID 에 해당하는 사용자의 모든 캘린더를 반환합니다.
    FLOW_CALENDAR_ID 설정 전 이 함수를 먼저 실행해 캘린더 ID 를 확인하세요.
    필요 환경변수: FLOW_USER_ID (필수)
    """
    print("\n=== 캘린더 목록 조회 ===")
    result = api.get_calendars(user_id=USER_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_default_calendar() -> None:
    """기본 캘린더 ID 조회.

    사용자의 기본(메인) 캘린더 ID 를 반환합니다.
    필요 환경변수: FLOW_USER_ID (필수)
    """
    print("\n=== 기본 캘린더 조회 ===")
    result = api.get_default_calendar(user_id=USER_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_search_subscribable_calendars() -> None:
    """구독 가능한 캘린더 검색.

    keyword 로 이용기관 내 공개 캘린더를 검색합니다.
    필요 환경변수: FLOW_USER_ID (필수)
    """
    print("\n=== 구독 가능 캘린더 검색 ===")
    result = api.search_subscribable_calendars(user_id=USER_ID, keyword="팀")
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_calendar_events() -> None:
    """날짜 범위 내 일정 목록 조회.

    FLOW_EVENT_SRNO 설정 전 이 함수로 일정 일련번호를 확인하세요.
    필요 환경변수: FLOW_USER_ID (필수)
    """
    print("\n=== 일정 범위 조회 ===")
    result = api.get_calendar_events(
        user_id=USER_ID,
        start_date="2024-12-01",
        end_date="2024-12-31",
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_calendar_event() -> None:
    """단일 일정 상세 조회.

    필요 환경변수: FLOW_USER_ID (필수), FLOW_EVENT_SRNO (옵션)
    """
    print("\n=== 일정 상세 조회 ===")
    result = api.get_calendar_event(event_srno=EVENT_SRNO, user_id=USER_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_calendar_event() -> None:
    """새 일정 생성.

    is_all_day=True 로 설정하면 종일 일정으로 생성됩니다.
    필요 환경변수: FLOW_USER_ID (필수), FLOW_CALENDAR_ID (옵션)
    """
    print("\n=== 일정 생성 ===")
    request = CalendarEventCreateRequest(
        user_id=USER_ID,
        calendar_id=CALENDAR_ID,
        title="팀 회의",
        is_all_day=False,
        start_date_time="2024-12-10T14:00:00",
        end_date_time="2024-12-10T15:00:00",
        memo="분기 목표 점검",
    )
    result = api.create_calendar_event(request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_update_calendar_event() -> None:
    """기존 일정 수정.

    변경할 필드만 전달하면 됩니다.
    필요 환경변수: FLOW_USER_ID (필수), FLOW_EVENT_SRNO (옵션)
    """
    print("\n=== 일정 수정 ===")
    request = CalendarEventUpdateRequest(
        user_id=USER_ID,
        title="팀 회의 (수정됨)",
        memo="장소 변경: 회의실 B",
    )
    result = api.update_calendar_event(EVENT_SRNO, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_delete_calendar_event() -> None:
    """일정 삭제.

    FLOW_EVENT_SRNO 에 해당하는 일정을 영구 삭제합니다. 복구 불가.
    필요 환경변수: FLOW_USER_ID (필수), FLOW_EVENT_SRNO (옵션)
    """
    print("\n=== 일정 삭제 ===")
    result = api.delete_calendar_event(EVENT_SRNO, user_id=USER_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    # 조회 함수는 FLOW_USER_ID 만 있으면 바로 실행 가능
    example_get_calendars()
    example_get_default_calendar()
    # example_search_subscribable_calendars()
    # example_get_calendar_events()      # FLOW_EVENT_SRNO 확인
    # example_get_calendar_event()       # FLOW_EVENT_SRNO 필요
    # example_create_calendar_event()    # FLOW_CALENDAR_ID 필요
    # example_update_calendar_event()    # FLOW_EVENT_SRNO 필요
    # example_delete_calendar_event()    # FLOW_EVENT_SRNO 필요
