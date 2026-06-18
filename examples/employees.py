"""Flow Employees API v1 예시 스크립트.

[기능 설명]
    플로우 사용자(구성원)를 조회하고 생성·수정합니다.
    HR 시스템 연동, 사용자 프로비저닝/디프로비저닝 자동화에 활용합니다.

[필수 환경변수]
    FLOW_API_KEY : Flow API 인증 키
                   이것만 있으면 get_employees() 목록 조회는 바로 실행 가능합니다.
    FLOW_USER_ID : 단일 사용자 조회·수정 시 대상 사용자 ID (이메일 형식)

[옵션 환경변수]
    없음 — 생성/수정 예시의 사용자 정보는 코드 내 더미 데이터를 직접 수정하세요.

[주의사항]
    사용자 ID 는 이용기관 내 고유해야 하며, 이메일 형식을 권장합니다.
    생성 예시의 "newuser@your-domain.com" 등은 실제 값으로 교체 후 실행하세요.
"""

import json

from flow_api import FlowClient
from flow_api.api.employees import EmployeesV1API
from flow_api.config import USER_ID
from flow_api.models.employees import (
    EmployeeBulkCreateRequest,
    EmployeeBulkUpdateItem,
    EmployeeBulkUpdateRequest,
    EmployeeCreateRequest,
    EmployeeUpdateRequest,
)

# 클라이언트 초기화 — FLOW_API_KEY 환경변수를 자동으로 읽어 인증 헤더에 설정
client = FlowClient()
api = EmployeesV1API(client)


def example_get_employees() -> None:
    """전체 사용자 목록 조회.

    이용기관의 모든 구성원을 반환합니다. cursor 로 페이지네이션 지원.
    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 사용자 목록 조회 ===")
    result = api.get_employees()
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_employees_by_division() -> None:
    """특정 부서 사용자 조회.

    division_code 부서 소속 구성원만 반환합니다.
    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 부서별 사용자 조회 ===")
    result = api.get_employees(division_code="DEV-001")   # 실제 부서 코드로 교체
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_employee() -> None:
    """단일 사용자 상세 조회.

    FLOW_USER_ID 사용자의 프로필 전체를 반환합니다.
    필요 환경변수: FLOW_USER_ID (필수)
    """
    print("\n=== 단일 사용자 조회 ===")
    result = api.get_employee(USER_ID)    # FLOW_USER_ID
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_employee() -> None:
    """사용자(구성원) 추가.

    신규 구성원을 플로우에 등록합니다.
    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 사용자 생성 ===")
    request = EmployeeCreateRequest(
        user_id="newuser@your-domain.com",     # 신규 사용자 ID — 직접 변경
        name="홍길동",
        email="newuser@your-domain.com",
        division_code="DEV-001",
        position="사원",
        job_title="개발자",
    )
    result = api.create_employee(request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_employees_bulk() -> None:
    """복수 사용자 일괄 추가.

    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 사용자 일괄 생성 ===")
    request = EmployeeBulkCreateRequest(
        employees=[
            EmployeeCreateRequest(user_id="user1@your-domain.com", name="김철수", division_code="DEV-FE"),
            EmployeeCreateRequest(user_id="user2@your-domain.com", name="이영희", division_code="DEV-BE"),
        ]
    )
    result = api.create_employees_bulk(request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_update_employee() -> None:
    """단일 사용자 정보 수정.

    수정할 필드만 전달하면 됩니다.
    필요 환경변수: FLOW_USER_ID (필수)
    """
    print("\n=== 사용자 수정 ===")
    request = EmployeeUpdateRequest(position="대리", job_title="시니어 개발자")
    result = api.update_employee(USER_ID, request)   # FLOW_USER_ID
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_update_employees_bulk() -> None:
    """복수 사용자 일괄 수정.

    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 사용자 일괄 수정 ===")
    request = EmployeeBulkUpdateRequest(
        employees=[
            EmployeeBulkUpdateItem(user_id="user1@your-domain.com", position="주임"),
            EmployeeBulkUpdateItem(user_id="user2@your-domain.com", division_code="DEV-FE"),
        ]
    )
    result = api.update_employees_bulk(request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    # 목록 조회는 FLOW_API_KEY 만 있으면 바로 실행 가능
    example_get_employees()
    # example_get_employees_by_division()
    # example_get_employee()                # FLOW_USER_ID 필요
    # example_create_employee()             # 중복 ID 시 오류
    # example_create_employees_bulk()       # 중복 ID 시 오류
    # example_update_employee()             # FLOW_USER_ID 필요
    # example_update_employees_bulk()
