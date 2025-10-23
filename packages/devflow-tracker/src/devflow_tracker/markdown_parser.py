import re
import yaml
from pathlib import Path
from datetime import date
import logging

from devflow_tracker.models import ProjectMetadata, ChecklistItem, MarkdownDocument

logger = logging.getLogger(__name__)


def parse_markdown_document(file_path: Path) -> MarkdownDocument:
    content = file_path.read_text()
    metadata = None
    checklists = []

    # Parse YAML front matter
    yaml_match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if yaml_match:
        yaml_str = yaml_match.group(1)
        try:
            metadata_dict = yaml.safe_load(yaml_str)
            # Convert date string to date object if present
            if 'last_updated' in metadata_dict and isinstance(metadata_dict['last_updated'], str):
                metadata_dict['last_updated'] = date.fromisoformat(metadata_dict['last_updated'])
            metadata = ProjectMetadata(**metadata_dict)
        except yaml.YAMLError as e:
            logger.error(f"Error parsing YAML in {file_path}: {e}")
        except Exception as e:
            logger.error(f"Error validating metadata in {file_path}: {e}")

    # Parse checklists
    checklist_pattern = re.compile(r"^- \[(x| )?\\] (.*)$")
    for line in content.splitlines():
        match = checklist_pattern.match(line)
        if match:
            completed = match.group(1) == 'x'
            description = match.group(2).strip()
            checklists.append(ChecklistItem(description=description, completed=completed))

    return MarkdownDocument(file_path=str(file_path), metadata=metadata, checklists=checklists)
