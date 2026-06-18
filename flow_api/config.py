"""Flow Open API 설정 및 상수 모듈.

환경변수 우선순위: .env 파일 → 시스템 환경변수 → 기본값(DEFAULT_* 상수)
"""

import os

from dotenv import load_dotenv

load_dotenv()

# ── API 기본 URL ───────────────────────────────────────────────────────────────
# 환경변수 FLOW_BASE_URL 로 오버라이드 가능 (프록시/스테이징 환경용)
BASE_URL: str = os.getenv("FLOW_BASE_URL", "https://api.flow.team")

# ── API 버전 경로 상수 ─────────────────────────────────────────────────────────
API_V1: str = "/v1"
API_V2: str = "/v2"

# ── 요청 헤더 상수 ─────────────────────────────────────────────────────────────
DEFAULT_CONTENT_TYPE: str = "application/json"
API_KEY_HEADER: str = "x-flow-api-key"

# =============================================================================
# 환경변수 로드 — .env 파일 또는 시스템 환경변수에서 읽음
# 인증/식별 정보는 코드에 하드코딩하지 않고 반드시 이 방식으로 관리
# =============================================================================

# [필수] Flow API 인증 키
API_KEY: str = os.getenv("FLOW_API_KEY", "")

# [필수] 테스트용 공통 사용자 ID (이메일 형식)
USER_ID: str = os.getenv("FLOW_USER_ID", "")

# [필수] 테스트용 프로젝트 ID
PROJECT_ID: str = os.getenv("FLOW_PROJECT_ID", "")

# [필수] 알림봇 ID (이메일 형식)
BOT_ID: str = os.getenv("FLOW_BOT_ID", "")

# [필수] 채팅방 ID
CHAT_ROOM_ID: str = os.getenv("FLOW_CHAT_ROOM_ID", "")

# [옵션] 알림 수신자 ID — 미설정 시 USER_ID 로 fallback
RECEIVER_ID: str = os.getenv("FLOW_RECEIVER_ID", "") or USER_ID

# [옵션] 캘린더 ID (일정 생성 시 필요)
CALENDAR_ID: str = os.getenv("FLOW_CALENDAR_ID", "")

# [옵션] 일정 일련번호 (일정 수정/삭제 시 필요)
EVENT_SRNO: str = os.getenv("FLOW_EVENT_SRNO", "")

# [옵션] 업무 ID (업무 수정 시 필요)
TASK_ID: str = os.getenv("FLOW_TASK_ID", "")

# [옵션] 상태 컬럼 ID (업무 생성/상태 수정 시 필요)
STATUS_COLUMN_ID: str = os.getenv("FLOW_STATUS_COLUMN_ID", "")

# [옵션] 업무 담당자 ID — 미설정 시 USER_ID 로 fallback
WORKER_ID: str = os.getenv("FLOW_WORKER_ID", "") or USER_ID
