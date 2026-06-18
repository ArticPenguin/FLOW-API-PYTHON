"""Flow Divisions API 예시 스크립트.

[기능 설명]
    플로우 조직도(부서)를 조회하고 부서를 생성·수정합니다.
    HR 시스템과 조직 구조를 동기화하거나 신규 팀 온보딩 시 활용합니다.

[필수 환경변수]
    FLOW_API_KEY : Flow API 인증 키
                   이것만 있으면 get_divisions() 조회는 바로 실행 가능합니다.

[옵션 환경변수]
    없음 — 부서 코드/이름은 생성·수정 예시 데이터이므로 코드에서 직접 수정하세요.

[주의사항]
    생성/수정 예시의 부서 코드("DEV-001" 등)는 예시 값입니다.
    실제 이용기관의 부서 체계에 맞게 코드 내 값을 변경하세요.
    부서 코드는 이용기관 내에서 고유해야 합니다.
"""

import json

from flow_api import FlowClient
from flow_api.api.divisions import DivisionsAPI
from flow_api.models.divisions import (
    DivisionBulkCreateRequest,
    DivisionBulkUpdateItem,
    DivisionBulkUpdateRequest,
    DivisionCreateRequest,
    DivisionUpdateRequest,
)

# 클라이언트 초기화 — FLOW_API_KEY 환경변수를 자동으로 읽어 인증 헤더에 설정
client = FlowClient()
api = DivisionsAPI(client)


def example_get_divisions() -> None:
    """전체 부서 목록 조회.

    이용기관의 모든 부서를 계층 구조와 함께 반환합니다.
    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 부서 목록 조회 ===")
    result = api.get_divisions()
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_get_divisions_with_keyword() -> None:
    """부서명 키워드 검색.

    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 부서 키워드 검색 ===")
    result = api.get_divisions(keyword="개발")
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_division() -> None:
    """단일 부서 생성.

    parent_code=None 이면 최상위 부서로 생성됩니다.
    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 부서 생성 ===")
    request = DivisionCreateRequest(
        code="DEV-001",
        name="개발팀",
        parent_code=None,
        order=1,
    )
    result = api.create_division(request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_create_divisions_bulk() -> None:
    """복수 부서 일괄 생성.

    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 부서 일괄 생성 ===")
    request = DivisionBulkCreateRequest(
        divisions=[
            DivisionCreateRequest(code="DEV-FE", name="프론트엔드팀", parent_code="DEV-001"),
            DivisionCreateRequest(code="DEV-BE", name="백엔드팀", parent_code="DEV-001"),
        ]
    )
    result = api.create_divisions_bulk(request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_update_division() -> None:
    """단일 부서 정보 수정.

    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 부서 수정 ===")
    request = DivisionUpdateRequest(name="개발본부")
    result = api.update_division("DEV-001", request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


def example_update_divisions_bulk() -> None:
    """복수 부서 일괄 수정.

    필요 환경변수: FLOW_API_KEY (필수)
    """
    print("\n=== 부서 일괄 수정 ===")
    request = DivisionBulkUpdateRequest(
        divisions=[
            DivisionBulkUpdateItem(code="DEV-FE", name="FE팀"),
            DivisionBulkUpdateItem(code="DEV-BE", name="BE팀"),
        ]
    )
    result = api.update_divisions_bulk(request)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    # 조회는 FLOW_API_KEY 만 있으면 바로 실행 가능
    example_get_divisions()
    # example_get_divisions_with_keyword()
    # example_create_division()
    # example_create_divisions_bulk()
    # example_update_division()
    # example_update_divisions_bulk()
