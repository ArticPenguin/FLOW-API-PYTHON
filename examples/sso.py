"""Flow SSO API 예시 스크립트.

[기능 설명]
    RSA 공개키 조회 및 SSO(Single Sign-On) 기반 프로젝트 링크를 관리합니다.
    외부 시스템에서 플로우 프로젝트로 자동 로그인 연동을 구현할 때 활용합니다.

[SSO 흐름]
    1. get_public_key()     RSA 공개키 획득
    2. 공개키로 사용자 정보 RSA 암호화
    3. 암호화된 토큰으로 플로우 로그인 URL 생성 → 사용자 자동 로그인 처리

[필수 환경변수]
    FLOW_API_KEY : Flow API 인증 키
                   get_public_key() 는 이것만 있으면 바로 실행 가능합니다.

[옵션 환경변수]
    FLOW_USER_ID    : SSO 참여자의 플로우 사용자 ID (이메일 형식)
    FLOW_PROJECT_ID : SSO 단일 프로젝트 조회 시 대상 프로젝트 ID

[권장 실행 순서]
    1. get_public_key()                    공개키 확인 및 SSO 준비
    2. get_sso_projects_by_participant()   FLOW_USER_ID 의 참여 프로젝트 목록 확인
    3. get_sso_project()                   단일 프로젝트 SSO 링크 획득
"""

import json

from flow_api import FlowClient
from flow_api.api.sso import SSOAPI
from flow_api.config import PROJECT_ID, USER_ID

# 클라이언트 초기화 — FLOW_API_KEY 환경변수를 자동으로 읽어 인증 헤더에 설정
client = FlowClient()
api = SSOAPI(client)


def example_get_public_key() -> None:
    """RSA Public Key 생성·조회.

    반환된 공개키로 사용자 정보를 RSA 암호화한 뒤 SSO 로그인 URL 에 사용합니다.
    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== RSA Public Key 조회 ===")
    result = api.get_public_key()
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_sso_projects_by_participant() -> None:
    """SSO 참여자의 참여 프로젝트 목록 조회.

    필요 환경변수: FLOW_USER_ID (필수)
    """
    print("\n=== SSO 참여 프로젝트 목록 조회 ===")
    result = api.get_sso_projects_by_participant(USER_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_sso_project() -> None:
    """SSO 단일 프로젝트 조회.

    필요 환경변수: FLOW_PROJECT_ID (필수), FLOW_USER_ID (필수)
    """
    print("\n=== SSO 단일 프로젝트 조회 ===")
    result = api.get_sso_project(PROJECT_ID, USER_ID)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    # FLOW_API_KEY 만 있으면 공개키 조회 바로 실행 가능
    example_get_public_key()
    # example_get_sso_projects_by_participant()   # FLOW_USER_ID 필요
    # example_get_sso_project()                   # FLOW_PROJECT_ID, FLOW_USER_ID 필요
