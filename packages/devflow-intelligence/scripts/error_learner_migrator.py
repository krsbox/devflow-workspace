#!/usr/bin/env python3

import json
import sys
from pathlib import Path

# Add devflow-intelligence src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from datetime import datetime

from code_review_toolkit.knowledge_base import KnowledgeBase, Learning


def migrate_error_learner_data(error_learner_kb_path: Path):
    """
    Migrates error data from error_learner.py's errors.json into the main KnowledgeBase.
    """
    errors_file = error_learner_kb_path / "errors.json"

    if not errors_file.exists():
        print(f"Error: errors.json not found at {errors_file}")
        return

    try:
        with open(errors_file, encoding="utf-8") as f:
            error_data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error decoding errors.json: {e}")
        return

    kb = KnowledgeBase()
    migrated_count = 0

    for error_id, error_entry in error_data.items():
        learning_entry = Learning(
            id=f"error_learner_{error_id}",
            type="error_learner_error",
            issue=error_entry.get("message", "Unknown error message"),
            symptom=(
                f"Context: {error_entry.get('context', 'N/A')}, "
                f"Script: {error_entry.get('script', 'N/A')}"
            ),
            solution="Investigate and fix the reported error.",  # Placeholder solution
            effectiveness=0.0,  # Initial effectiveness
            applied_count=0,
            success_count=0,
            category=error_entry.get("category", "general"),
            tags=["error_learner", error_entry.get("category", "general")],
            created_at=error_entry.get("timestamp", datetime.now().isoformat()),
            last_applied=error_entry.get("timestamp", datetime.now().isoformat()),
        )
        kb.add_learning(learning_entry)
        migrated_count += 1

    print(f"Successfully migrated {migrated_count} error_learner findings to the KnowledgeBase.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: error_learner_migrator.py <path_to_error_learner_kb>")
        print("Example: error_learner_migrator.py data/test_error_learner_kb/knowledge_base")
        sys.exit(1)

    error_learner_kb_path = Path(sys.argv[1])
    migrate_error_learner_data(error_learner_kb_path)
