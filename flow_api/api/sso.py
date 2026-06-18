"""Flow SSO API — SSO 로그인 관련 API 클래스."""

from __future__ import annotations

from typing import Any

from ..client import FlowClient

_SSO_BASE = "/v1/sso"


class SSOAPI:
    """SSO 로그인 API.

    RSA Public Key 생성 및 프로젝트 링크 SSO 기능을 제공합니다.

    Args:
        client: FlowClient 인스턴스.
    """

    def __init__(self, client: FlowClient) -> None:
        self._client = client

    def get_public_key(self) -> dict[str, Any]:
        """RSA Public Key를 생성·조회합니다.

        SSO 연동 시 사용자 정보를 암호화하기 위한 RSA 공개키를 반환합니다.

        Returns:
            RSA Public Key 데이터.
        """
        return self._client.get(_SSO_BASE)

    def get_sso_projects_by_participant(
        self,
        participant_id: str,
    ) -> dict[str, Any]:
        """SSO 참여자가 참여 중인 프로젝트 목록을 조회합니다.

        Args:
            participant_id: 참여자 ID.

        Returns:
            프로젝트 목록 데이터.
        """
        return self._client.get(f"{_SSO_BASE}/projects/participants/{participant_id}")

    def get_sso_project(
        self,
        project_id: str,
        participant_id: str,
    ) -> dict[str, Any]:
        """SSO 참여자의 단일 프로젝트를 조회합니다.

        Args:
            project_id: 프로젝트 ID.
            participant_id: 참여자 ID.

        Returns:
            프로젝트 데이터.
        """
        return self._client.get(
            f"{_SSO_BASE}/projects/{project_id}/participants/{participant_id}"
        )
