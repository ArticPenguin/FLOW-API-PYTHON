"""Flow Posts API — 게시글(업무/일정/할일) 관련 API 클래스."""

from __future__ import annotations

from typing import Any

from ..client import FlowClient
from ..models.posts import (
    PostCreateRequest,
    ScheduleCreateRequest,
    TaskCreateRequest,
    TodoCreateRequest,
)

_POSTS_BASE = "/v1/posts/projects"


class PostsAPI:
    """게시글 API.

    프로젝트 내 게시글·업무·일정·할일의 조회/생성/수정 기능을 제공합니다.

    Args:
        client: FlowClient 인스턴스.
    """

    def __init__(self, client: FlowClient) -> None:
        self._client = client

    def get_project_posts(
        self,
        project_id: str,
        cursor: str | None = None,
    ) -> dict[str, Any]:
        """프로젝트 내 게시글 목록을 조회합니다.

        Args:
            project_id: 프로젝트 ID.
            cursor: 페이징 커서 (선택).

        Returns:
            게시글 목록 데이터.
        """
        params: dict[str, Any] = {}
        if cursor is not None:
            params["cursor"] = cursor
        return self._client.get(
            f"{_POSTS_BASE}/{project_id}",
            params=params,
        )

    def create_post(
        self,
        project_id: str,
        request: PostCreateRequest,
    ) -> dict[str, Any]:
        """프로젝트에 게시글을 작성합니다.

        Args:
            project_id: 게시글을 작성할 프로젝트 ID.
            request: 게시글 작성 요청 데이터.

        Returns:
            작성된 게시글 데이터.
        """
        return self._client.post(
            f"{_POSTS_BASE}/{project_id}",
            json=request.to_dict(),
        )

    def create_task(
        self,
        project_id: str,
        request: TaskCreateRequest,
    ) -> dict[str, Any]:
        """프로젝트에 업무를 작성합니다.

        Args:
            project_id: 프로젝트 ID.
            request: 업무 작성 요청 데이터.

        Returns:
            작성된 업무 데이터.
        """
        return self._client.post(
            f"{_POSTS_BASE}/{project_id}/tasks",
            json=request.to_dict(),
        )

    def update_task_status(
        self,
        project_id: str,
        task_id: str,
        status_column_id: str,
    ) -> dict[str, Any]:
        """업무 상태를 수정합니다.

        Args:
            project_id: 프로젝트 ID.
            task_id: 업무 ID.
            status_column_id: 변경할 상태 컬럼 ID.

        Returns:
            수정 결과 데이터.
        """
        path = f"{_POSTS_BASE}/{project_id}/tasks/{task_id}/status"
        return self._client.patch(path, json={"statusColumnId": status_column_id})

    def update_task_start_date(
        self,
        project_id: str,
        task_id: str,
        start_date: str,
    ) -> dict[str, Any]:
        """업무 시작일을 수정합니다.

        Args:
            project_id: 프로젝트 ID.
            task_id: 업무 ID.
            start_date: 새 시작일 (YYYY-MM-DD).

        Returns:
            수정 결과 데이터.
        """
        path = f"{_POSTS_BASE}/{project_id}/tasks/{task_id}/start-date"
        return self._client.patch(path, json={"startDate": start_date})

    def update_task_end_date(
        self,
        project_id: str,
        task_id: str,
        end_date: str,
    ) -> dict[str, Any]:
        """업무 마감일을 수정합니다.

        Args:
            project_id: 프로젝트 ID.
            task_id: 업무 ID.
            end_date: 새 마감일 (YYYY-MM-DD).

        Returns:
            수정 결과 데이터.
        """
        path = f"{_POSTS_BASE}/{project_id}/tasks/{task_id}/end-date"
        return self._client.patch(path, json={"endDate": end_date})

    def update_task_priority(
        self,
        project_id: str,
        task_id: str,
        priority: str,
    ) -> dict[str, Any]:
        """업무 우선순위를 수정합니다.

        Args:
            project_id: 프로젝트 ID.
            task_id: 업무 ID.
            priority: 우선순위 값.

        Returns:
            수정 결과 데이터.
        """
        path = f"{_POSTS_BASE}/{project_id}/tasks/{task_id}/priority"
        return self._client.patch(path, json={"priority": priority})

    def update_task_worker(
        self,
        project_id: str,
        task_id: str,
        worker_id: str,
    ) -> dict[str, Any]:
        """업무 담당자를 수정합니다.

        Args:
            project_id: 프로젝트 ID.
            task_id: 업무 ID.
            worker_id: 새 담당자 사용자 ID.

        Returns:
            수정 결과 데이터.
        """
        path = f"{_POSTS_BASE}/{project_id}/tasks/{task_id}/worker"
        return self._client.patch(path, json={"workerId": worker_id})

    def create_schedule(
        self,
        project_id: str,
        request: ScheduleCreateRequest,
    ) -> dict[str, Any]:
        """프로젝트에 일정을 작성합니다.

        Args:
            project_id: 프로젝트 ID.
            request: 일정 작성 요청 데이터.

        Returns:
            작성된 일정 데이터.
        """
        return self._client.post(
            f"{_POSTS_BASE}/{project_id}/schedules",
            json=request.to_dict(),
        )

    def create_todo(
        self,
        project_id: str,
        request: TodoCreateRequest,
    ) -> dict[str, Any]:
        """프로젝트에 할일을 작성합니다.

        Args:
            project_id: 프로젝트 ID.
            request: 할일 작성 요청 데이터.

        Returns:
            작성된 할일 데이터.
        """
        return self._client.post(
            f"{_POSTS_BASE}/{project_id}/todos",
            json=request.to_dict(),
        )
