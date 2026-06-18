# Flow API Python

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-blue)
![Unofficial](https://img.shields.io/badge/status-unofficial-orange)

한국 협업툴 **플로우(flow.team)** 의 Open API를 Python에서 편리하게 사용할 수 있도록 만든 비공식 래퍼 라이브러리입니다.

`requests`로 직접 API를 호출하는 대신, 인증 헤더 설정 · HTTP 상태코드별 예외 변환 · 요청 데이터 모델을 캡슐화하여 제공합니다. 모니터링 시스템, CI/CD 파이프라인, ERP 등 외부 시스템과 플로우를 자동으로 연동할 때 활용할 수 있습니다.

> **비공식 프로젝트입니다.** 플로우(flow.team) 운영사와 공식적인 관련이 없으며, 공식 지원을 제공하지 않습니다. 플로우 Open API의 공식 문서는 [https://api.flow.team](https://api.flow.team)에서 확인하세요.

---

## 목차

- [주요 기능](#주요-기능)
- [설치 방법](#설치-방법)
- [환경변수 설정](#환경변수-설정)
- [빠른 시작](#빠른-시작)
- [사용 예제](#사용-예제)
- [에러 처리](#에러-처리)
- [프로젝트 구조](#프로젝트-구조)
- [주의사항 및 면책](#주의사항-및-면책)

---

## 주요 기능

각 도메인별로 API 클래스가 분리되어 있습니다.

| 클래스 | import 경로 | 주요 기능 |
|---|---|---|
| `BotsAPI` | `flow_api.api.bots` | 알림봇으로 메시지 전송, 게시글·업무·일정 자동 작성 |
| `CalendarsAPI` | `flow_api.api.calendars` | 캘린더 목록 조회, 일정 생성·수정·삭제 |
| `ChatsAPI` | `flow_api.api.chats` | 채팅방 조회, 메시지 전송, 참여자 초대 |
| `DivisionsAPI` | `flow_api.api.divisions` | 부서 목록 조회, 단건/일괄 생성·수정 |
| `EmployeesV1API` | `flow_api.api.employees` | 구성원 조회·생성·수정 (v1) |
| `EmployeesV2API` | `flow_api.api.employees` | 구성원 조회 (v2 beta) |
| `PostsAPI` | `flow_api.api.posts` | 게시글·업무·일정·할일 조회·생성·수정 |
| `ProjectsAPI` | `flow_api.api.projects` | 프로젝트 조회·생성, 참여자·컬럼 관리 |
| `SSOAPI` | `flow_api.api.sso` | RSA 공개키 조회, SSO 프로젝트 조회 |

---

## 설치 방법

Python 3.10 이상이 필요합니다.

```bash
# 1. 저장소 클론
git clone https://github.com/<your-username>/flow-api-python.git
cd flow-api-python

# 2. 패키지 설치 (편집 가능 모드 권장)
pip install -e .
```

`pip install -e .` 로 설치하면 `flow_api` 패키지가 어느 위치에서든 import 가능해져,
`examples/` 디렉토리의 예제 스크립트도 바로 실행할 수 있습니다.

> 라이브러리 코드 없이 의존성만 설치하려면 `pip install -r requirements.txt` 를 사용할 수 있으나,
> 이 경우 예제 스크립트는 **프로젝트 루트 디렉토리에서** 실행해야 `flow_api` import가 동작합니다.

`requirements.txt`에 포함된 패키지:

```
requests>=2.31.0
python-dotenv>=1.0.0
```

개발용 도구(pytest, ruff, mypy)까지 설치하려면:

```bash
pip install -e ".[dev]"
```

---

## 환경변수 설정

`.env.example`을 복사하여 `.env` 파일을 만든 뒤, 실제 값을 채워 넣습니다.

```bash
cp .env.example .env
```

`.env` 파일은 `.gitignore`에 등록되어 있으므로 Git에 커밋되지 않습니다. 실제 API 키나 사용자 정보를 코드에 직접 넣지 마세요.

### 환경변수 목록

| 변수명 | 필수 여부 | 설명 |
|---|---|---|
| `FLOW_API_KEY` | 필수 | Flow Open API 인증 키. 플로우 관리자 페이지에서 발급 |
| `FLOW_USER_ID` | 필수 | 테스트에 사용할 사용자 ID (이메일 형식) |
| `FLOW_PROJECT_ID` | 필수 | 테스트에 사용할 프로젝트 ID (숫자) |
| `FLOW_BOT_ID` | 필수 | 알림을 발송할 알림봇 ID (이메일 형식) |
| `FLOW_CHAT_ROOM_ID` | 필수 | 테스트에 사용할 채팅방 ID (숫자) |
| `FLOW_RECEIVER_ID` | 옵션 | 알림 수신자 ID. 미설정 시 `FLOW_USER_ID`로 대체 |
| `FLOW_CALENDAR_ID` | 옵션 | 일정 생성 시 사용할 캘린더 ID |
| `FLOW_EVENT_SRNO` | 옵션 | 일정 수정·삭제 시 사용할 일정 일련번호 |
| `FLOW_TASK_ID` | 옵션 | 업무 수정 시 사용할 업무 ID |
| `FLOW_STATUS_COLUMN_ID` | 옵션 | 업무 생성·상태 수정 시 사용할 상태 컬럼 ID |
| `FLOW_WORKER_ID` | 옵션 | 업무 담당자 수정 시 사용할 사용자 ID. 미설정 시 `FLOW_USER_ID`로 대체 |
| `FLOW_BASE_URL` | 옵션 | API Base URL 오버라이드. 기본값: `https://api.flow.team` |

API 키 발급 경로: 플로우 관리자 로그인 → API Key 관리 페이지 (`https://api.flow.team/admin/openapi/keys`)

---

## 빠른 시작

### 1. FlowClient 초기화

`FlowClient`는 모든 API 요청에 공통으로 사용되는 HTTP 클라이언트입니다. 기본적으로 환경변수 `FLOW_API_KEY`를 자동으로 읽어 인증 헤더(`x-flow-api-key`)에 설정합니다.

```python
from flow_api import FlowClient

# 환경변수 FLOW_API_KEY 를 자동으로 사용
client = FlowClient()

# 또는 API 키를 직접 전달
client = FlowClient(api_key="your-api-key-here")
```

### 2. API 클래스 초기화 및 호출

`FlowClient` 인스턴스를 각 API 클래스에 전달하여 사용합니다.

```python
from flow_api import FlowClient
from flow_api.api.bots import BotsAPI

client = FlowClient()
bots_api = BotsAPI(client)

# 사용 가능한 알림봇 목록 조회
result = bots_api.get_bots()
print(result)
```

---

## 사용 예제

`examples/` 디렉토리의 예제 스크립트(`bots.py`, `posts.py`, `projects.py` 등)를 참고하면 각 도메인별 전체 사용 흐름을 확인할 수 있습니다.

### 알림봇으로 메시지 전송

외부 시스템(모니터링, CI/CD 등)에서 플로우 사용자에게 알림을 보낼 때 활용합니다.

```python
from flow_api import FlowClient
from flow_api.api.bots import BotsAPI
from flow_api.models.bots import BotNotificationRequest

client = FlowClient()
api = BotsAPI(client)

request = BotNotificationRequest(
    receiver_id="user@your-domain.com",
    title="배포 완료 알림",
    contents="프로덕션 배포가 정상적으로 완료되었습니다.",
    url="https://your-dashboard.example.com",
)
result = api.send_notification("notification-bot@your-domain.com", request)
print(result)
```

### 다수 수신자에게 일괄 알림 전송 (최대 50명)

```python
from flow_api import FlowClient
from flow_api.api.bots import BotsAPI
from flow_api.models.bots import BotNotificationBulkRequest, BotNotificationRequest

client = FlowClient()
api = BotsAPI(client)

request = BotNotificationBulkRequest(
    receivers=[
        BotNotificationRequest(
            receiver_id="user1@your-domain.com",
            title="시스템 점검 안내",
            contents="오늘 오후 11시부터 새벽 1시까지 시스템 점검이 진행됩니다.",
        ),
        BotNotificationRequest(
            receiver_id="user2@your-domain.com",
            title="시스템 점검 안내",
            contents="오늘 오후 11시부터 새벽 1시까지 시스템 점검이 진행됩니다.",
        ),
    ]
)
result = api.send_notification_bulk("notification-bot@your-domain.com", request)
```

### 알림봇으로 프로젝트에 업무 자동 생성

```python
from flow_api import FlowClient
from flow_api.api.bots import BotsAPI
from flow_api.models.bots import BotTaskRequest

client = FlowClient()
api = BotsAPI(client)

request = BotTaskRequest(
    project_id="123456",
    title="긴급 버그 수정",
    contents="프로덕션 환경에서 결제 오류가 발생했습니다. 즉시 확인이 필요합니다.",
)
result = api.create_task("notification-bot@your-domain.com", request)
```

### 채팅방에 메시지 전송

```python
from flow_api import FlowClient
from flow_api.api.chats import ChatsAPI
from flow_api.models.chats import ChatMessageRequest

client = FlowClient()
api = ChatsAPI(client)

request = ChatMessageRequest(content="안녕하세요, 자동화 메시지입니다.")
result = api.send_message("99999", request)
```

### 프로젝트 목록 조회

```python
from flow_api import FlowClient
from flow_api.api.projects import ProjectsAPI

client = FlowClient()
api = ProjectsAPI(client)

result = api.get_projects()
print(result)
```

### 구성원 목록 조회

```python
from flow_api import FlowClient
from flow_api.api.employees import EmployeesV1API

client = FlowClient()
api = EmployeesV1API(client)

# 전체 구성원 조회
result = api.get_employees()

# 이름으로 검색
result = api.get_employees(keyword="홍길동")

# 특정 부서 구성원만 조회
result = api.get_employees(division_code="DEPT-001")
```

---

## 에러 처리

모든 API 요청 실패는 `flow_api.exceptions` 모듈의 커스텀 예외로 변환됩니다.

### 예외 클래스 계층

| 예외 클래스 | HTTP 상태 코드 | 발생 상황 |
|---|---|---|
| `FlowAPIError` | (기본) | 모든 API 오류의 기반 클래스 |
| `FlowAuthenticationError` | 401 | API 키가 없거나 유효하지 않음 |
| `FlowForbiddenError` | 403 | 해당 리소스에 대한 접근 권한 없음 |
| `FlowNotFoundError` | 404 | 요청한 리소스를 찾을 수 없음 |
| `FlowValidationError` | 400 | 요청 파라미터 형식 또는 값 오류 |
| `FlowServerError` | 5xx | 플로우 서버 내부 오류 |

모든 예외는 `FlowAPIError`를 상속하므로, 하나의 `except` 절로 모든 API 오류를 잡을 수 있습니다.

### try/except 예시

```python
from flow_api import (
    FlowClient,
    FlowAPIError,
    FlowAuthenticationError,
    FlowNotFoundError,
    FlowValidationError,
)
from flow_api.api.bots import BotsAPI
from flow_api.models.bots import BotNotificationRequest

client = FlowClient()
api = BotsAPI(client)

try:
    request = BotNotificationRequest(
        receiver_id="user@your-domain.com",
        title="테스트 알림",
        contents="테스트 메시지입니다.",
    )
    result = api.send_notification("bot@your-domain.com", request)
    print("전송 성공:", result)

except FlowAuthenticationError as e:
    # API 키가 잘못된 경우
    print(f"인증 실패: {e} (code={e.code}, error_code={e.error_code})")

except FlowNotFoundError as e:
    # 봇 ID 또는 수신자 ID가 존재하지 않는 경우
    print(f"리소스 없음: {e}")

except FlowValidationError as e:
    # 요청 파라미터가 잘못된 경우
    print(f"요청 오류: {e}")

except FlowAPIError as e:
    # 위에서 처리되지 않은 모든 API 오류
    print(f"API 오류: {e} (code={e.code})")
```

---

## 프로젝트 구조

```
flow-api-python/
│
├── flow_api/                   # SDK 본체 패키지
│   ├── __init__.py             # FlowClient 및 예외 클래스 공개 export
│   ├── client.py               # 공통 HTTP 클라이언트 (FlowClient)
│   ├── config.py               # .env 환경변수 로드 및 상수 정의
│   ├── exceptions.py           # 커스텀 예외 클래스
│   │
│   ├── api/                    # 도메인별 API 클래스
│   │   ├── __init__.py
│   │   ├── bots.py             # BotsAPI
│   │   ├── calendars.py        # CalendarsAPI
│   │   ├── chats.py            # ChatsAPI
│   │   ├── divisions.py        # DivisionsAPI
│   │   ├── employees.py        # EmployeesV1API, EmployeesV2API
│   │   ├── posts.py            # PostsAPI
│   │   ├── projects.py         # ProjectsAPI
│   │   └── sso.py              # SSOAPI
│   │
│   └── models/                 # 요청 데이터 모델 (dataclass)
│       ├── bots.py
│       ├── calendars.py
│       ├── chats.py
│       ├── divisions.py
│       ├── employees.py
│       ├── posts.py
│       └── projects.py
│
├── examples/                   # 실행 가능한 예제 스크립트
│   ├── bots.py                 # 알림봇 예제
│   ├── calendars.py            # 캘린더 예제
│   ├── chats.py                # 채팅 예제
│   ├── divisions.py            # 부서 예제
│   ├── employees.py            # 구성원(v1) 예제
│   ├── employees_v2.py         # 구성원(v2) 예제
│   ├── posts.py                # 게시글/업무 예제
│   ├── projects.py             # 프로젝트 예제
│   └── sso.py                  # SSO 예제
│
├── tests/                      # 단위 테스트 (pytest)
│   ├── test_client.py
│   └── test_models.py
│
├── pyproject.toml              # 패키지/빌드/린터/테스트 설정
├── .env.example                # 환경변수 설정 가이드
├── .gitignore
└── requirements.txt
```

---

## 예제 스크립트 실행 방법

각 도메인 예제 스크립트는 독립적으로 실행할 수 있습니다.

```bash
# 1. .env 파일에 필요한 환경변수를 설정한 뒤

# 알림봇 목록 조회 (FLOW_API_KEY만 있으면 동작)
python examples/bots.py

# 프로젝트 목록 조회
python examples/projects.py

# 채팅방 목록 조회
python examples/chats.py
```

각 스크립트 상단의 docstring에 필요한 환경변수와 실행 순서가 설명되어 있습니다. 처음 사용하는 경우 `examples/bots.py`의 `get_bots()` 또는 `examples/projects.py`의 `get_projects()`를 먼저 실행하여 봇 ID와 프로젝트 ID를 확인하는 것을 권장합니다.

---

## 주의사항 및 면책

- 이 프로젝트는 **비공식 개인 프로젝트**입니다. 플로우(flow.team)와 공식적인 관련이 없습니다.
- 플로우 Open API의 사양 변경에 따라 이 라이브러리가 정상 동작하지 않을 수 있습니다.
- `.env` 파일에 저장된 API 키는 절대 외부에 노출되지 않도록 주의하세요. `.gitignore`에 `.env`가 등록되어 있으므로 커밋되지 않습니다.
- 플로우 API의 이용 약관 및 요청 한도를 확인한 뒤 사용하세요.

---

## 라이선스

이 래퍼 코드는 **Apache License 2.0** 하에 배포됩니다. 전문은 [`LICENSE`](./LICENSE) 파일을 참고하세요.

```
Copyright 2026 fast1597

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0
```

단, 이 라이선스는 **이 래퍼 코드에만 적용**됩니다.
이 프로젝트는 플로우(flow.team) Open API를 호출하는 **비공식 래퍼**이며,
플로우 Open API 자체(명세·서비스)와 "FLOW"·"flow.team" 명칭·상표에 대한 모든 권리는 플로우 운영사에 있습니다.
Apache License 2.0은 상표권을 부여하지 않으며(제6조), 이 저장소의 어떤 내용도
플로우의 API·서비스·상표에 대한 권리를 부여하지 않습니다.
플로우 API 이용 시에는 플로우의 공식 이용약관 및 API 정책을 따라야 합니다. (자세한 고지는 [`NOTICE`](./NOTICE) 참고)
