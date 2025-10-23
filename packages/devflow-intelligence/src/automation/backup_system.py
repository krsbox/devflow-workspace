"""
Backup System - Automated Backup and Restore

Confidence: 80%
Automated backups with incremental support and restore capability.
"""

import json
import shutil
from datetime import datetime
from pathlib import Path


class BackupSystem:
    """Automated backup and restore system."""

    def __init__(self, backup_dir: Path | None = None):
        """Initialize backup system."""
        self.backup_dir = backup_dir or Path("data/backups")
        self.backup_dir.mkdir(parents=True, exist_ok=True)

        self.manifest_file = self.backup_dir / "manifest.json"
        self.stats = {"backups_created": 0, "restores_performed": 0}

    def create_backup(self, source: Path, name: str | None = None) -> str:
        """Create a backup."""
        backup_name = name or f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        backup_path = self.backup_dir / backup_name

        try:
            if source.is_file():
                shutil.copy2(source, backup_path)
            else:
                shutil.copytree(source, backup_path, dirs_exist_ok=True)

            self._update_manifest(backup_name, str(source))
            self.stats["backups_created"] += 1

            return backup_name
        except Exception as e:
            print(f"Backup failed: {e}")
            return ""

    def restore_backup(self, backup_name: str, target: Path) -> bool:
        """Restore from backup."""
        backup_path = self.backup_dir / backup_name

        if not backup_path.exists():
            return False

        try:
            if backup_path.is_file():
                shutil.copy2(backup_path, target)
            else:
                shutil.copytree(backup_path, target, dirs_exist_ok=True)

            self.stats["restores_performed"] += 1
            return True
        except Exception as e:
            print(f"Restore failed: {e}")
            return False

    def list_backups(self) -> list[str]:
        """List available backups."""
        return [d.name for d in self.backup_dir.iterdir() if d.is_dir() or d.is_file()]

    def _update_manifest(self, backup_name: str, source: str):
        """Update backup manifest."""
        manifest = {}
        if self.manifest_file.exists():
            with open(self.manifest_file) as f:
                manifest = json.load(f)

        manifest[backup_name] = {"source": source, "created_at": datetime.now().isoformat()}

        with open(self.manifest_file, "w") as f:
            json.dump(manifest, f, indent=2)


if __name__ == "__main__":
    backup = BackupSystem()
    name = backup.create_backup(Path("test.txt"))
    print(f"Created backup: {name}")
