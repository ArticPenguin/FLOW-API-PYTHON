"""Flow Employees API v2 (beta) 예시 스크립트.

[기능 설명]
    v2 API는 사용자 조회 기능만 제공합니다 (생성/수정 없음).
    v1 대비 keyword 검색 파라미터를 지원합니다.

[필수 환경변수]
    FLOW_API_KEY : Flow API 인증 키
                   이것만 있으면 모든 v2 조회 함수 실행 가능합니다.

[옵션 환경변수]
    FLOW_USER_ID : 단일 사용자 조회 시 대상 사용자 ID
                   미설정 시 get_employee() 예시는 주석 처리 상태로 실행됩니다.

[v1 vs v2 차이]
    v1 : 목록/단일 조회 + 생성 + 수정 (전체 CRUD)
    v2 : 목록 조회 (keyword 추가) + 단일 조회만 제공 (beta)
"""

import json

from flow_api import FlowClient
from flow_api.api.employees import EmployeesV2API
from flow_api.config import USER_ID

# 클라이언트 초기화 — FLOW_API_KEY 환경변수를 자동으로 읽어 인증 헤더에 설정
client = FlowClient()
api = EmployeesV2API(client)


def example_get_employees() -> None:
    """전체 사용자 목록 조회 (v2).

    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 사용자 목록 조회 (v2) ===")
    result = api.get_employees()
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_employees_with_keyword() -> None:
    """사용자 이름 키워드 검색 (v2).

    v1 에 없는 v2 전용 기능입니다.
    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 사용자 검색 (v2) ===")
    result = api.get_employees(keyword="홍길동")   # 실제 이름으로 교체
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_employee() -> None:
    """단일 사용자 상세 조회 (v2).

    필요 환경변수: FLOW_USER_ID (필수)
    """
    print("\n=== 단일 사용자 조회 (v2) ===")
    result = api.get_employee(USER_ID)   # FLOW_USER_ID
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    # FLOW_API_KEY 만 있으면 목록 조회 바로 실행 가능
    example_get_employees()
    # example_get_employees_with_keyword()
    # example_get_employee()   # FLOW_USER_ID 필요
