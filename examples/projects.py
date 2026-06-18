"""Flow Projects API 예시 스크립트.

[기능 설명]
    플로우 프로젝트를 조회·생성하고, 참여자 추가 및 상태 컬럼 확인을 수행합니다.
    다른 API 예시 스크립트의 전제 조건인 FLOW_PROJECT_ID 확인을 여기서 시작하세요.

[필수 환경변수]
    FLOW_API_KEY    : Flow API 인증 키
                     이것만 있으면 get_projects() 조회는 바로 실행 가능합니다.
    FLOW_PROJECT_ID : 참여자·컬럼 조회 및 참여자 추가 시 대상 프로젝트 ID
                     먼저 get_projects() 를 실행해 ID 를 확인하세요.

[옵션 환경변수]
    FLOW_USER_ID : 특정 사용자가 참여 중인 프로젝트 조회 시 사용
                   미설정 시 get_projects_by_participant() 예시는 주석 처리로 실행됩니다.

[권장 실행 순서]
    1. get_projects()               FLOW_PROJECT_ID 확인 후 .env 에 저장
    2. get_project_status_columns() FLOW_STATUS_COLUMN_ID 확인 (posts.py 에서 사용)
    3. get_project_participants()   현재 참여자 목록 확인
    4. add_project_participants()   신규 참여자 추가
"""

import json

from flow_api import FlowClient
from flow_api.api.projects import ProjectsAPI
from flow_api.config import PROJECT_ID, USER_ID
from flow_api.models.projects import ProjectCreateRequest, ProjectParticipantsRequest

# 클라이언트 초기화 — FLOW_API_KEY 환경변수를 자동으로 읽어 인증 헤더에 설정
client = FlowClient()
api = ProjectsAPI(client)


def example_get_projects() -> None:
    """전체 프로젝트 목록 조회.

    이용기관의 모든 프로젝트를 반환합니다.
    응답에서 project_id 를 확인해 FLOW_PROJECT_ID 에 설정하세요.
    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 프로젝트 목록 조회 ===")
    result = api.get_projects()
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_projects_by_participant() -> None:
    """특정 사용자가 참여 중인 프로젝트 조회.

    필요 환경변수: FLOW_USER_ID (필수)
    """
    print("\n=== 참여 중인 프로젝트 조회 ===")
    result = api.get_projects_by_participant(USER_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_project_participants() -> None:
    """프로젝트 참여자 목록 조회.

    필요 환경변수: FLOW_PROJECT_ID (필수)
    """
    print("\n=== 프로젝트 참여자 조회 ===")
    result = api.get_project_participants(PROJECT_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_project_columns() -> None:
    """프로젝트 컬럼 목록 조회.

    필요 환경변수: FLOW_PROJECT_ID (필수)
    """
    print("\n=== 프로젝트 컬럼 조회 ===")
    result = api.get_project_columns(PROJECT_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_project_status_columns() -> None:
    """프로젝트 상태 컬럼 목록 조회.

    응답의 status_column_id 를 posts.py 의 FLOW_STATUS_COLUMN_ID 에 설정하세요.
    필요 환경변수: FLOW_PROJECT_ID (필수)
    """
    print("\n=== 프로젝트 상태 컬럼 조회 ===")
    result = api.get_project_status_columns(PROJECT_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_project() -> None:
    """프로젝트 생성.

    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 프로젝트 생성 ===")
    request = ProjectCreateRequest(
        name="2024 Q4 개발 프로젝트",
        description="4분기 주요 기능 개발 및 배포",
    )
    result = api.create_project(request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_add_project_participants() -> None:
    """프로젝트에 참여자 추가.

    필요 환경변수: FLOW_PROJECT_ID (필수)
    """
    print("\n=== 프로젝트 참여자 추가 ===")
    request = ProjectParticipantsRequest(
        participant_ids=[
            "member1@your-domain.com",
            "member2@your-domain.com",
        ]
    )
    result = api.add_project_participants(PROJECT_ID, request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    # 전체 목록 조회는 FLOW_API_KEY 만 있으면 바로 실행 가능
    example_get_projects()
    # example_get_projects_by_participant()     # FLOW_USER_ID 필요
    # example_get_project_participants()        # FLOW_PROJECT_ID 필요
    # example_get_project_columns()             # FLOW_PROJECT_ID 필요
    # example_get_project_status_columns()      # FLOW_PROJECT_ID 필요
    # example_create_project()
    # example_add_project_participants()        # FLOW_PROJECT_ID 필요
