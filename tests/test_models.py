"""데이터 모델 단위 테스트."""

from __future__ import annotations

from flow_api.models.bots import (
    BotNotificationBulkRequest,
    BotNotificationRequest,
    BotPostRequest,
    BotScheduleRequest,
    BotTaskRequest,
)
from flow_api.models.calendars import CalendarEventCreateRequest, CalendarEventUpdateRequest
from flow_api.models.chats import ChatMessageRequest, ChatParticipantsRequest
from flow_api.models.common import FileAttachment, PaginationParams
from flow_api.models.divisions import (
    DivisionBulkCreateRequest,
    DivisionBulkUpdateItem,
    DivisionBulkUpdateRequest,
    DivisionCreateRequest,
    DivisionUpdateRequest,
)
from flow_api.models.employees import (
    EmployeeBulkCreateRequest,
    EmployeeBulkUpdateItem,
    EmployeeBulkUpdateRequest,
    EmployeeCreateRequest,
    EmployeeUpdateRequest,
)
from flow_api.models.posts import (
    PostCreateRequest,
    ScheduleCreateRequest,
    TaskCreateRequest,
    TodoCreateRequest,
)
from flow_api.models.projects import ProjectCreateRequest, ProjectParticipantsRequest


# ── common ────────────────────────────────────────────────────────────────────

def test_file_attachment_to_dict() -> None:
    fa = FileAttachment(file_name="test.txt", file_contents="base64data")
    assert fa.to_dict() == {"fileName": "test.txt", "fileContents": "base64data"}


def test_pagination_params_with_cursor() -> None:
    pp = PaginationParams(cursor="100")
    assert pp.to_dict() == {"cursor": "100"}


def test_pagination_params_none_cursor_excluded() -> None:
    """cursor가 None이면 딕셔너리에 포함되지 않아야 합니다."""
    pp = PaginationParams()
    assert pp.to_dict() == {}


# ── bots ──────────────────────────────────────────────────────────────────────

def test_bot_notification_request_required_only() -> None:
    req = BotNotificationRequest(receiver_id="user@co.com", title="제목", contents="본문")
    d = req.to_dict()
    assert d == {"receiverId": "user@co.com", "title": "제목", "contents": "본문"}
    assert "url" not in d


def test_bot_notification_request_with_url() -> None:
    req = BotNotificationRequest(
        receiver_id="u@co.com", title="T", contents="C", url="https://example.com"
    )
    assert req.to_dict()["url"] == "https://example.com"


def test_bot_notification_bulk_request() -> None:
    r1 = BotNotificationRequest(receiver_id="a@co.com", title="T1", contents="C1")
    r2 = BotNotificationRequest(receiver_id="b@co.com", title="T2", contents="C2")
    bulk = BotNotificationBulkRequest(receivers=[r1, r2])
    d = bulk.to_dict()
    assert len(d["receivers"]) == 2
    assert d["receivers"][0]["receiverId"] == "a@co.com"


def test_bot_post_request_no_files() -> None:
    req = BotPostRequest(project_id="123", title="게시글", contents="내용")
    d = req.to_dict()
    assert "files" not in d


def test_bot_post_request_with_files() -> None:
    req = BotPostRequest(
        project_id="123",
        title="게시글",
        contents="내용",
        files=[FileAttachment("f.txt", "data")],
    )
    assert "files" in req.to_dict()


def test_bot_task_request_optional_contents() -> None:
    req = BotTaskRequest(project_id="123", title="업무")
    d = req.to_dict()
    assert "contents" not in d


def test_bot_schedule_request_optional_fields() -> None:
    req = BotScheduleRequest(
        project_id="123",
        title="일정",
        is_all_day=False,
        start_date_time="2024-12-01T10:00:00",
        end_date_time="2024-12-01T11:00:00",
    )
    d = req.to_dict()
    assert d["isAllDay"] is False
    assert "memo" not in d
    assert "viewPermission" not in d


# ── calendars ─────────────────────────────────────────────────────────────────

def test_calendar_event_create_request() -> None:
    req = CalendarEventCreateRequest(
        user_id="u@co.com",
        calendar_id="cal1",
        title="회의",
        is_all_day=False,
        start_date_time="2024-12-10T14:00:00",
        end_date_time="2024-12-10T15:00:00",
    )
    d = req.to_dict()
    assert d["calendarId"] == "cal1"
    assert "memo" not in d


def test_calendar_event_update_partial() -> None:
    req = CalendarEventUpdateRequest(user_id="u@co.com", title="수정 제목")
    d = req.to_dict()
    assert d["title"] == "수정 제목"
    assert "isAllDay" not in d


# ── chats ─────────────────────────────────────────────────────────────────────

def test_chat_message_no_files() -> None:
    req = ChatMessageRequest(contents="안녕하세요")
    d = req.to_dict()
    assert d == {"contents": "안녕하세요"}


def test_chat_participants_request() -> None:
    req = ChatParticipantsRequest(participant_ids=["a@co.com", "b@co.com"])
    assert req.to_dict() == {"participantIds": ["a@co.com", "b@co.com"]}


# ── divisions ─────────────────────────────────────────────────────────────────

def test_division_create_optional_excluded() -> None:
    req = DivisionCreateRequest(code="DEV", name="개발팀")
    d = req.to_dict()
    assert "parentCode" not in d
    assert "order" not in d


def test_division_bulk_create() -> None:
    bulk = DivisionBulkCreateRequest(divisions=[
        DivisionCreateRequest(code="A", name="A팀"),
        DivisionCreateRequest(code="B", name="B팀"),
    ])
    assert len(bulk.to_dict()["divisions"]) == 2


def test_division_update_empty_dict() -> None:
    """수정할 필드가 없으면 빈 딕셔너리를 반환해야 합니다."""
    req = DivisionUpdateRequest()
    assert req.to_dict() == {}


def test_division_bulk_update_item() -> None:
    item = DivisionBulkUpdateItem(code="DEV", name="개발본부")
    d = item.to_dict()
    assert d["code"] == "DEV"
    assert d["name"] == "개발본부"
    assert "parentCode" not in d


# ── employees ─────────────────────────────────────────────────────────────────

def test_employee_create_required_only() -> None:
    req = EmployeeCreateRequest(user_id="u@co.com", name="홍길동")
    d = req.to_dict()
    assert d == {"userId": "u@co.com", "name": "홍길동"}


def test_employee_create_with_optional() -> None:
    req = EmployeeCreateRequest(
        user_id="u@co.com", name="홍길동", position="대리", division_code="DEV"
    )
    d = req.to_dict()
    assert d["position"] == "대리"
    assert d["divisionCode"] == "DEV"


def test_employee_update_empty_dict() -> None:
    assert EmployeeUpdateRequest().to_dict() == {}


def test_employee_bulk_update_item_user_id_required() -> None:
    item = EmployeeBulkUpdateItem(user_id="u@co.com")
    d = item.to_dict()
    assert d["userId"] == "u@co.com"
    assert len(d) == 1


# ── posts ─────────────────────────────────────────────────────────────────────

def test_post_create_request() -> None:
    req = PostCreateRequest(title="주간 보고", contents="내용")
    d = req.to_dict()
    assert d == {"title": "주간 보고", "contents": "내용"}


def test_task_create_request_optional_excluded() -> None:
    req = TaskCreateRequest(title="업무", status_column_id="col1")
    d = req.to_dict()
    assert "contents" not in d
    assert "assigneeId" not in d


def test_schedule_create_request() -> None:
    req = ScheduleCreateRequest(
        title="회의", is_all_day=True,
        start_date_time="2024-12-01T00:00:00",
        end_date_time="2024-12-01T23:59:59",
    )
    d = req.to_dict()
    assert d["isAllDay"] is True
    assert "memo" not in d


def test_todo_create_optional_contents_excluded() -> None:
    req = TodoCreateRequest(title="할일")
    assert req.to_dict() == {"title": "할일"}


# ── projects ──────────────────────────────────────────────────────────────────

def test_project_create_no_description() -> None:
    req = ProjectCreateRequest(name="신규 프로젝트")
    d = req.to_dict()
    assert d == {"name": "신규 프로젝트"}


def test_project_participants_request() -> None:
    req = ProjectParticipantsRequest(participant_ids=["a@co.com"])
    assert req.to_dict() == {"participantIds": ["a@co.com"]}
