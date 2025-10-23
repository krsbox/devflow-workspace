from pathlib import Path
from typing import List
import logging

from devflow_tracker.models import MarkdownDocument, ProjectStatus, WorkspaceStatus
from devflow_tracker.markdown_parser import parse_markdown_document

logger = logging.getLogger(__name__)


def scan_project_directory(project_path: Path) -> ProjectStatus:
    markdown_documents: List[MarkdownDocument] = []
    for md_file in project_path.rglob("*.md"):
        if md_file.is_file():
            try:
                doc = parse_markdown_document(md_file)
                markdown_documents.append(doc)
            except Exception as e:
                logger.error(f"Error processing {md_file}: {e}")

    project_name = project_path.name
    overall_status = "Unknown"
    completion_percentage = 0.0

    # Basic aggregation for project status (can be expanded)
    if markdown_documents:
        completed_checklists = 0
        total_checklists = 0
        for doc in markdown_documents:
            if doc.checklists:
                total_checklists += len(doc.checklists)
                completed_checklists += sum(1 for item in doc.checklists if item.completed)
        
        if total_checklists > 0:
            completion_percentage = (completed_checklists / total_checklists) * 100
            if completion_percentage == 100:
                overall_status = "Complete"
            elif completion_percentage > 0:
                overall_status = "In Progress"
            else:
                overall_status = "Not Started"
        
        # If no checklists, try to infer from metadata status
        else:
            for doc in markdown_documents:
                if doc.metadata and doc.metadata.status:
                    if "complete" in doc.metadata.status.lower():
                        overall_status = "Complete"
                        completion_percentage = 100.0
                        break
                    elif "progress" in doc.metadata.status.lower() or "ready" in doc.metadata.status.lower():
                        overall_status = "In Progress"
                        # Cannot determine percentage without checklists, keep 0 or infer differently
                        break

    return ProjectStatus(
        project_name=project_name,
        markdown_documents=markdown_documents,
        overall_status=overall_status,
        completion_percentage=completion_percentage
    )


def scan_workspace(project_paths: List[Path]) -> WorkspaceStatus:
    projects_status: List[ProjectStatus] = []
    for path in project_paths:
        projects_status.append(scan_project_directory(path))
    
    # Aggregate overall workspace status (can be expanded)
    overall_health = "Good"
    if any(p.overall_status == "In Progress" for p in projects_status):
        overall_health = "In Progress"
    if any(p.overall_status == "Unknown" for p in projects_status):
        overall_health = "Needs Attention"

    return WorkspaceStatus(projects=projects_status, overall_health=overall_health)
