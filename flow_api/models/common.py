"""Flow API 공통 데이터 모델."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class FileAttachment:
    """첨부 파일 정보.

    Attributes:
        file_name: 파일명 (특수문자 \\, /, :, *, ?, ", <, >, | 불가).
        file_contents: Base64 인코딩된 파일 내용.
    """

    file_name: str
    file_contents: str  # Base64 인코딩

    def to_dict(self) -> dict[str, str]:
        """API 요청용 딕셔너리로 변환합니다."""
        return {"fileName": self.file_name, "fileContents": self.file_contents}


@dataclass
class PaginationParams:
    """페이지네이션 공통 파라미터.

    Attributes:
        cursor: 페이징 커서 (기본값 0, 숫자만 허용).
    """

    cursor: str | None = None

    def to_dict(self) -> dict[str, Any]:
        """API 요청용 딕셔너리로 변환합니다. None 값은 제외합니다."""
        data: dict[str, Any] = {}
        if self.cursor is not None:
            data["cursor"] = self.cursor
        return data
