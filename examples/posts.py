"""Flow Posts API 예시 스크립트.

[기능 설명]
    플로우 프로젝트 내 게시글·업무·일정·할일을 조회하고 생성·수정합니다.
    외부 이슈 트래커, CI/CD, 알림 시스템과 연동해 자동으로 항목을 생성할 때 활용합니다.

[필수 환경변수]
    FLOW_API_KEY    : Flow API 인증 키
    FLOW_PROJECT_ID : 대상 프로젝트 ID (숫자)
                      먼저 projects.py 의 get_projects() 로 확인하세요.

[옵션 환경변수]
    FLOW_TASK_ID          : 업무 수정 함수에서 사용할 업무 ID
                            get_project_posts() 응답에서 확인 가능
    FLOW_STATUS_COLUMN_ID : 업무 상태 변경 시 사용할 상태 컬럼 ID
                            projects.py 의 get_project_status_columns() 로 확인
    FLOW_WORKER_ID        : 업무 담당자 ID — 미설정 시 FLOW_USER_ID 로 대체

[권장 실행 순서]
    1. projects.py get_projects()           FLOW_PROJECT_ID 확인
    2. get_project_posts()                  기존 게시글 확인
    3. create_post() / create_task() 등     항목 생성
    4. FLOW_TASK_ID, FLOW_STATUS_COLUMN_ID 설정
    5. update_task_status() 등 수정 함수 실행
"""

import json

from flow_api import FlowClient
from flow_api.api.posts import PostsAPI
from flow_api.config import PROJECT_ID, STATUS_COLUMN_ID, TASK_ID, WORKER_ID
from flow_api.models.posts import (
    PostCreateRequest,
    ScheduleCreateRequest,
    TaskCreateRequest,
    TodoCreateRequest,
)

# 클라이언트 초기화 — FLOW_API_KEY 환경변수를 자동으로 읽어 인증 헤더에 설정
client = FlowClient()
api = PostsAPI(client)


def example_get_project_posts() -> None:
    """프로젝트 게시글·업무·일정·할일 목록 조회.

    FLOW_PROJECT_ID 프로젝트의 모든 포스트 항목을 반환합니다.
    필요 환경변수: FLOW_PROJECT_ID (필수)
    """
    print("\n=== 프로젝트 게시글 조회 ===")
    result = api.get_project_posts(PROJECT_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_post() -> None:
    """프로젝트에 게시글 작성.

    필요 환경변수: FLOW_PROJECT_ID (필수)
    """
    print("\n=== 게시글 작성 ===")
    request = PostCreateRequest(
        title="주간 업무 보고",
        contents="이번 주 진행한 업무 내용입니다.\n- 기능 A 개발 완료\n- 버그 B 수정 중",
    )
    result = api.create_post(PROJECT_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_task() -> None:
    """프로젝트에 업무 작성.

    필요 환경변수: FLOW_PROJECT_ID (필수), FLOW_STATUS_COLUMN_ID (옵션)
    """
    print("\n=== 업무 작성 ===")
    request = TaskCreateRequest(
        title="로그인 기능 개발",
        status_column_id=STATUS_COLUMN_ID or None,
        contents="OAuth 2.0 소셜 로그인 구현",
        start_date="2024-12-01",
        end_date="2024-12-15",
        priority="HIGH",
    )
    result = api.create_task(PROJECT_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_update_task_status() -> None:
    """업무 상태 변경.

    필요 환경변수: FLOW_PROJECT_ID (필수), FLOW_TASK_ID (옵션), FLOW_STATUS_COLUMN_ID (옵션)
    """
    print("\n=== 업무 상태 변경 ===")
    result = api.update_task_status(PROJECT_ID, TASK_ID, STATUS_COLUMN_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_update_task_dates() -> None:
    """업무 시작일·마감일 변경.

    필요 환경변수: FLOW_PROJECT_ID (필수), FLOW_TASK_ID (옵션)
    """
    print("\n=== 업무 날짜 변경 ===")
    start_result = api.update_task_start_date(PROJECT_ID, TASK_ID, "2024-12-05")
    end_result = api.update_task_end_date(PROJECT_ID, TASK_ID, "2024-12-20")
    print("시작일:", json.dumps(start_result, ensure_ascii=False, indent=2))
    print("마감일:", json.dumps(end_result, ensure_ascii=False, indent=2))


def example_update_task_priority() -> None:
    """업무 우선순위 변경.

    우선순위 값: URGENT / HIGH / NORMAL / LOW
    필요 환경변수: FLOW_PROJECT_ID (필수), FLOW_TASK_ID (옵션)
    """
    print("\n=== 업무 우선순위 변경 ===")
    result = api.update_task_priority(PROJECT_ID, TASK_ID, "URGENT")
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_update_task_worker() -> None:
    """업무 담당자 변경.

    FLOW_WORKER_ID 미설정 시 FLOW_USER_ID 를 자동으로 사용합니다.
    필요 환경변수: FLOW_PROJECT_ID (필수), FLOW_TASK_ID (옵션), FLOW_WORKER_ID (옵션)
    """
    print("\n=== 업무 담당자 변경 ===")
    result = api.update_task_worker(PROJECT_ID, TASK_ID, WORKER_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_schedule() -> None:
    """프로젝트에 일정 작성.

    필요 환경변수: FLOW_PROJECT_ID (필수)
    """
    print("\n=== 일정 작성 ===")
    request = ScheduleCreateRequest(
        title="스프린트 회고",
        is_all_day=False,
        start_date_time="2024-12-20T15:00:00",
        end_date_time="2024-12-20T16:00:00",
        memo="2주 스프린트 마무리 회의",
    )
    result = api.create_schedule(PROJECT_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_todo() -> None:
    """프로젝트에 할일 작성.

    필요 환경변수: FLOW_PROJECT_ID (필수)
    """
    print("\n=== 할일 작성 ===")
    request = TodoCreateRequest(
        title="API 문서 업데이트",
        contents="신규 엔드포인트 추가 내용 반영",
    )
    result = api.create_todo(PROJECT_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    # FLOW_PROJECT_ID 만 있으면 조회 바로 실행 가능
    example_get_project_posts()
    # example_create_post()
    # example_create_task()
    # example_update_task_status()    # FLOW_TASK_ID, FLOW_STATUS_COLUMN_ID 필요
    # example_update_task_dates()     # FLOW_TASK_ID 필요
    # example_update_task_priority()  # FLOW_TASK_ID 필요
    # example_update_task_worker()    # FLOW_TASK_ID, FLOW_WORKER_ID 필요
    # example_create_schedule()
    # example_create_todo()
