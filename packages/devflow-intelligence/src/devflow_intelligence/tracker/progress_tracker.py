import json
import os
from datetime import datetime


class ProgressTracker:
    def __init__(self, log_file="progress_log.json"):
        self.log_file = os.path.join(os.path.dirname(__file__), "..", "..", "..", "data", log_file)
        self._ensure_log_file_exists()

    def _ensure_log_file_exists(self):
        """Ensures the log file and its directory exist."""
        log_dir = os.path.dirname(self.log_file)
        os.makedirs(log_dir, exist_ok=True)
        if not os.path.exists(self.log_file):
            with open(self.log_file, "w") as f:
                json.dump([], f)

    def log_operation(self, operation_type, description, details=None):
        """Logs an operation with a timestamp and details."""
        timestamp = datetime.now().isoformat()
        log_entry = {
            "timestamp": timestamp,
            "operation_type": operation_type,
            "description": description,
            "details": details if details is not None else {},
        }
        self._append_to_log(log_entry)
        print(f"Logged operation: {operation_type} - {description}")

    def _append_to_log(self, entry):
        """Appends a new entry to the JSON log file."""
        with open(self.log_file, "r+") as f:
            logs = json.load(f)
            logs.append(entry)
            f.seek(0)  # Rewind to the beginning
            json.dump(logs, f, indent=4)
            f.truncate()  # Truncate any remaining old content

    def get_history(self):
        """Returns the full history of logged operations."""
        with open(self.log_file) as f:
            return json.load(f)

    def get_latest_status(self):
        """Returns the latest logged operation."""
        history = self.get_history()
        if history:
            return history[-1]
        return None


if __name__ == "__main__":
    # Example usage:
    tracker = ProgressTracker()
    tracker.log_operation("init", "Initialized DevFlow Intelligence system")
    tracker.log_operation("knowledge_extraction", "Extracted ignore patterns", {"count": 100})
    print("\nLatest Status:", tracker.get_latest_status())
    print("\nFull History:")
    for entry in tracker.get_history():
        print(entry)
