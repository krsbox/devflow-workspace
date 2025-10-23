from datetime import date
from typing import List, Optional

from pydantic import BaseModel, Field


class ProjectMetadata(BaseModel):
    project_name: str
    status: str
    last_updated: date
    tags: List[str] = Field(default_factory=list)
    confidence_level: Optional[str] = None
    remote_repository: Optional[str] = None


class ChecklistItem(BaseModel):
    description: str
    completed: bool


class MarkdownDocument(BaseModel):
    file_path: str
    metadata: Optional[ProjectMetadata] = None
    checklists: List[ChecklistItem] = Field(default_factory=list)


class ProjectStatus(BaseModel):
    project_name: str
    markdown_documents: List[MarkdownDocument] = Field(default_factory=list)
    overall_status: str = "Unknown"
    completion_percentage: float = 0.0


class WorkspaceStatus(BaseModel):
    last_scanned: date = Field(default_factory=date.today)
    projects: List[ProjectStatus] = Field(default_factory=list)
    overall_health: str = "Good"
