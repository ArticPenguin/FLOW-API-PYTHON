"""Flow Projects API — 프로젝트 관련 API 클래스."""

from __future__ import annotations

from typing import Any

from ..client import FlowClient
from ..models.projects import ProjectCreateRequest, ProjectParticipantsRequest

_PROJECTS_BASE = "/v1/projects"


class ProjectsAPI:
    """프로젝트 API.

    프로젝트 조회·생성 및 참여자·컬럼 관리 기능을 제공합니다.

    Args:
        client: FlowClient 인스턴스.
    """

    def __init__(self, client: FlowClient) -> None:
        self._client = client

    def get_projects(self, cursor: str | None = None) -> dict[str, Any]:
        """프로젝트 목록을 조회합니다.

        Args:
            cursor: 페이징 커서 (선택).

        Returns:
            프로젝트 목록 데이터.
        """
        params: dict[str, Any] = {}
        if cursor is not None:
            params["cursor"] = cursor
        return self._client.get(_PROJECTS_BASE, params=params)

    def get_projects_by_participant(
        self,
        participant_id: str,
        cursor: str | None = None,
    ) -> dict[str, Any]:
        """특정 참여자가 속한 프로젝트 목록을 조회합니다.

        Args:
            participant_id: 참여자 ID.
            cursor: 페이징 커서 (선택).

        Returns:
            프로젝트 목록 데이터.
        """
        params: dict[str, Any] = {}
        if cursor is not None:
            params["cursor"] = cursor
        return self._client.get(
            f"{_PROJECTS_BASE}/participants/{participant_id}",
            params=params,
        )

    def get_project_participants(self, project_id: str) -> dict[str, Any]:
        """프로젝트 참여자 목록을 조회합니다.

        Args:
            project_id: 프로젝트 ID.

        Returns:
            참여자 목록 데이터.
        """
        return self._client.get(f"{_PROJECTS_BASE}/{project_id}/participants")

    def get_project_columns(self, project_id: str) -> dict[str, Any]:
        """프로젝트 컬럼 목록을 조회합니다.

        Args:
            project_id: 프로젝트 ID.

        Returns:
            컬럼 목록 데이터.
        """
        return self._client.get(f"{_PROJECTS_BASE}/{project_id}/columns")

    def get_project_status_columns(self, project_id: str) -> dict[str, Any]:
        """프로젝트 상태 컬럼 목록을 조회합니다.

        Args:
            project_id: 프로젝트 ID.

        Returns:
            상태 컬럼 목록 데이터.
        """
        return self._client.get(f"{_PROJECTS_BASE}/{project_id}/columns/status")

    def create_project(self, request: ProjectCreateRequest) -> dict[str, Any]:
        """새 프로젝트를 생성합니다.

        Args:
            request: 프로젝트 생성 요청 데이터.

        Returns:
            생성된 프로젝트 데이터.
        """
        return self._client.post(_PROJECTS_BASE, json=request.to_dict())

    def add_project_participants(
        self,
        project_id: str,
        request: ProjectParticipantsRequest,
    ) -> dict[str, Any]:
        """프로젝트에 참여자를 추가합니다.

        Args:
            project_id: 프로젝트 ID.
            request: 참여자 추가 요청 데이터.

        Returns:
            추가 결과 데이터.
        """
        return self._client.post(
            f"{_PROJECTS_BASE}/{project_id}/participants",
            json=request.to_dict(),
        )
