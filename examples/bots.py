"""Flow Bots API 예시 스크립트.

[기능 설명]
    플로우 알림봇을 통해 메시지·게시글·업무·일정을 자동으로 전송/생성합니다.
    외부 시스템(모니터링, CI/CD, ERP 등)과 플로우를 연동할 때 주로 활용됩니다.

[필수 환경변수]
    FLOW_API_KEY   : Flow API 인증 키
    FLOW_BOT_ID    : 알림을 발송할 알림봇 ID (이메일 형식)
                     먼저 get_bots() 를 실행하면 사용 가능한 봇 ID 목록을 확인할 수 있음
    FLOW_PROJECT_ID: 게시글·업무·일정 작성 시 대상 프로젝트 ID
                     projects.py 의 get_projects() 실행 후 응답에서 확인

[옵션 환경변수]
    FLOW_RECEIVER_ID: 알림 수신자 ID — 미설정 시 FLOW_USER_ID 로 대체
                      단일/일괄 알림 전송(send_notification, send_notification_bulk) 에서 사용

[실행 방법]
    1. .env 파일에 위 환경변수를 설정
    2. python bots.py 실행 → get_bots() 가 자동 실행됨
    3. 나머지 예시 함수는 주석 해제 후 실행
"""

import json

from flow_api import FlowClient
from flow_api.api.bots import BotsAPI
from flow_api.config import BOT_ID, PROJECT_ID, RECEIVER_ID
from flow_api.models.bots import (
    BotNotificationBulkRequest,
    BotNotificationRequest,
    BotPostRequest,
    BotScheduleRequest,
    BotTaskRequest,
)

# 클라이언트 초기화 — FLOW_API_KEY 환경변수를 자동으로 읽어 인증 헤더에 설정
client = FlowClient()
api = BotsAPI(client)


def example_get_bots() -> None:
    """알림봇 목록 조회.

    이용기관에서 사용 가능한 알림봇 전체를 반환합니다.
    FLOW_BOT_ID 설정 전 이 함수를 먼저 실행해 봇 ID를 확인하세요.
    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 알림봇 목록 조회 ===")
    result = api.get_bots()
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_send_notification() -> None:
    """단일 수신자에게 알림 메시지 전송.

    필요 환경변수: FLOW_BOT_ID (필수), FLOW_RECEIVER_ID (옵션 — 미설정 시 FLOW_USER_ID 사용)
    """
    print("\n=== 알림봇 메시지 전송 ===")
    request = BotNotificationRequest(
        receiver_id=RECEIVER_ID,
        title="휴가 신청서 결재 요청",
        contents="요청하신 요청서가 결재되었습니다.",
        url="https://flow.team",
    )
    result = api.send_notification(BOT_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_send_notification_bulk() -> None:
    """다수 수신자에게 알림 메시지 일괄 전송 (최대 50명).

    필요 환경변수: FLOW_BOT_ID (필수), FLOW_RECEIVER_ID (옵션)
    """
    print("\n=== 알림봇 메시지 일괄 전송 ===")
    request = BotNotificationBulkRequest(
        receivers=[
            BotNotificationRequest(
                receiver_id=RECEIVER_ID,
                title="공지사항",
                contents="시스템 점검이 예정되어 있습니다.",
            ),
        ]
    )
    result = api.send_notification_bulk(BOT_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_post() -> None:
    """알림봇으로 프로젝트에 게시글 작성.

    필요 환경변수: FLOW_BOT_ID (필수), FLOW_PROJECT_ID (필수)
    """
    print("\n=== 알림봇 게시글 작성 ===")
    request = BotPostRequest(
        project_id=PROJECT_ID,
        title="모니터링 알림",
        contents="모니터링 알림이 도착했습니다. 확인해주세요.",
    )
    result = api.create_post(BOT_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_task() -> None:
    """알림봇으로 프로젝트에 업무 작성.

    필요 환경변수: FLOW_BOT_ID (필수), FLOW_PROJECT_ID (필수)
    """
    print("\n=== 알림봇 업무 작성 ===")
    request = BotTaskRequest(
        project_id=PROJECT_ID,
        title="긴급 버그 수정",
        contents="프로덕션 환경에서 오류가 발생했습니다.",
    )
    result = api.create_task(BOT_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_schedule() -> None:
    """알림봇으로 프로젝트에 일정 작성.

    필요 환경변수: FLOW_BOT_ID (필수), FLOW_PROJECT_ID (필수)
    """
    print("\n=== 알림봇 일정 작성 ===")
    request = BotScheduleRequest(
        project_id=PROJECT_ID,
        title="팀 주간 회의",
        is_all_day=False,
        start_date_time="2024-12-01T10:00:00",
        end_date_time="2024-12-01T11:00:00",
        memo="매주 월요일 오전 10시",
    )
    result = api.create_schedule(BOT_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    # get_bots() 는 FLOW_API_KEY 만 있으면 바로 실행 가능
    example_get_bots()
    # example_send_notification()
    # example_send_notification_bulk()
    # example_create_post()
    # example_create_task()
    # example_create_schedule()
