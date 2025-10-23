import json
import hashlib
from pathlib import Path
from datetime import datetime, timedelta
from typing import Optional

class ReviewStateManager:
    def __init__(self, state_file: Path, stale_threshold_hours: int = 24):
        self.state_file = state_file
        self.stale_threshold = timedelta(hours=stale_threshold_hours)
        self.state = self._load_state()

    def _load_state(self) -> dict:
        if not self.state_file.exists():
            return {}
        try:
            with open(self.state_file, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}

    def _save_state(self):
        with open(self.state_file, 'w') as f:
            json.dump(self.state, f, indent=2)

    def get_file_state(self, filepath: Path, content: str) -> str:
        """
        Determines the state of a file (new, modified, stale, or unchanged).
        """
        file_path_str = str(filepath)
        current_hash = hashlib.sha256(content.encode()).hexdigest()

        if file_path_str not in self.state:
            return "new"

        last_state = self.state[file_path_str]
        last_reviewed_timestamp = datetime.fromisoformat(last_state["last_reviewed_timestamp"])
        
        if datetime.now() - last_reviewed_timestamp > self.stale_threshold:
            return "stale"

        if last_state["content_hash"] != current_hash:
            return "modified"

        return "unchanged"

    def update_file_state(self, filepath: Path, content: str, git_hash: Optional[str] = None):
        """
        Updates the state of a file after a review.
        """
        file_path_str = str(filepath)
        current_hash = hashlib.sha256(content.encode()).hexdigest()
        self.state[file_path_str] = {
            "last_reviewed_timestamp": datetime.now().isoformat(),
            "content_hash": current_hash,
            "git_hash": git_hash,
        }
        self._save_state()