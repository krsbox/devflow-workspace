import json
from pathlib import Path
from datetime import date

from devflow_tracker.models import WorkspaceStatus, ProjectStatus, MarkdownDocument, ProjectMetadata, ChecklistItem

class CustomEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, date):
            return obj.isoformat()
        if isinstance(obj, (WorkspaceStatus, ProjectStatus, MarkdownDocument, ProjectMetadata, ChecklistItem)):
            return obj.dict()
        return json.JSONEncoder.default(self, obj)

def save_workspace_status(status: WorkspaceStatus, file_path: Path):
    with open(file_path, "w") as f:
        json.dump(status, f, indent=4, cls=CustomEncoder)

def load_workspace_status(file_path: Path) -> Optional[WorkspaceStatus]:
    if not file_path.exists():
        return None
    with open(file_path, "r") as f:
        data = json.load(f)
    
    # Custom deserialization for date objects
    if 'last_scanned' in data and isinstance(data['last_scanned'], str):
        data['last_scanned'] = date.fromisoformat(data['last_scanned'])

    projects_data = data.get('projects', [])
    deserialized_projects = []
    for project_data in projects_data:
        markdown_docs_data = project_data.get('markdown_documents', [])
        deserialized_markdown_docs = []
        for doc_data in markdown_docs_data:
            metadata_data = doc_data.get('metadata')
            if metadata_data and 'last_updated' in metadata_data and isinstance(metadata_data['last_updated'], str):
                metadata_data['last_updated'] = date.fromisoformat(metadata_data['last_updated'])
            
            checklists_data = doc_data.get('checklists', [])
            deserialized_checklists = [ChecklistItem(**item) for item in checklists_data]

            deserialized_markdown_docs.append(MarkdownDocument(
                file_path=doc_data['file_path'],
                metadata=ProjectMetadata(**metadata_data) if metadata_data else None,
                checklists=deserialized_checklists
            ))
        deserialized_projects.append(ProjectStatus(
            project_name=project_data['project_name'],
            markdown_documents=deserialized_markdown_docs,
            overall_status=project_data['overall_status'],
            completion_percentage=project_data['completion_percentage']
        ))

    return WorkspaceStatus(
        last_scanned=data['last_scanned'],
        projects=deserialized_projects,
        overall_health=data['overall_health']
    )
