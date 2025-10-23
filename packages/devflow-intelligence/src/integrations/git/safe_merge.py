"""
Safe Merge System - Intelligent Git Merge with Safety Checks

Confidence: 85% (using git_diff_helper.py from toolkit)
Sources: git_diff_helper.py (10K lines)

Provides safe git merge operations with conflict detection, preview, and rollback.
"""

import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from src.core import safe_subprocess


@dataclass
class MergeResult:
    """Result of merge operation."""

    success: bool
    branch: str
    conflicts: list[str] = field(default_factory=list)
    files_changed: list[str] = field(default_factory=list)
    message: str = ""
    can_rollback: bool = True
    backup_ref: str | None = None


class SafeMerger:
    """
    Safe git merge with conflict detection and rollback.

    Features:
    - Pre-merge analysis
    - Conflict detection
    - Merge preview
    - Auto-rollback on failure
    - Backup creation

    Confidence: 85%
    """

    def __init__(self, repo_path: Path | None = None):
        """Initialize safe merger."""
        self.repo_path = repo_path or Path.cwd()
        self.stats = {
            "merges_attempted": 0,
            "merges_succeeded": 0,
            "merges_failed": 0,
            "conflicts_detected": 0,
            "rollbacks_performed": 0,
        }

    def safe_merge(
        self, branch: str, strategy: str = "recursive", auto_rollback: bool = True
    ) -> MergeResult:
        """
        Perform safe merge with conflict detection.

        Args:
            branch: Branch to merge
            strategy: Merge strategy
            auto_rollback: Rollback on failure

        Returns:
            MergeResult with operation details
        """
        self.stats["merges_attempted"] += 1

        # Create backup
        backup_ref = self._create_backup()

        # Check for conflicts
        conflicts = self._detect_conflicts(branch)

        if conflicts:
            self.stats["conflicts_detected"] += len(conflicts)
            return MergeResult(
                success=False,
                branch=branch,
                conflicts=conflicts,
                message=f"Conflicts detected: {len(conflicts)} files",
                backup_ref=backup_ref,
            )

        # Attempt merge
        success, files_changed, error = self._execute_merge(branch, strategy)

        if success:
            self.stats["merges_succeeded"] += 1
            return MergeResult(
                success=True,
                branch=branch,
                files_changed=files_changed,
                message="Merge completed successfully",
                backup_ref=backup_ref,
            )
        else:
            self.stats["merges_failed"] += 1

            # Rollback if enabled
            if auto_rollback:
                self._rollback(backup_ref)
                self.stats["rollbacks_performed"] += 1

            return MergeResult(
                success=False,
                branch=branch,
                message=f"Merge failed: {error}",
                can_rollback=True,
                backup_ref=backup_ref,
            )

    def preview_merge(self, branch: str) -> dict[str, Any]:
        """Preview merge without executing."""
        conflicts = self._detect_conflicts(branch)
        files = self._get_merge_files(branch)

        return {
            "branch": branch,
            "conflicts": conflicts,
            "files_to_change": files,
            "safe_to_merge": len(conflicts) == 0,
        }

    def rollback(self, backup_ref: str) -> bool:
        """Rollback to backup reference."""
        return self._rollback(backup_ref)

    def get_statistics(self) -> dict[str, Any]:
        """Get merge statistics."""
        return {
            **self.stats,
            "success_rate": (
                self.stats["merges_succeeded"] / self.stats["merges_attempted"]
                if self.stats["merges_attempted"] > 0
                else 0
            ),
        }

    # ==================== Private Methods ====================

    def _create_backup(self) -> str:
        """Create backup reference."""
        try:
            result = safe_subprocess.run(
                ["git", "rev-parse", "HEAD"],
                capture_output=True,
                text=True,
                check=True,
                cwd=self.repo_path,
                timeout=30,  # Added timeout
            )
            return result.stdout.strip()
        except Exception as e:
            logging.error(f"Failed to create backup reference: {e}")
            return ""

    def _detect_conflicts(self, branch: str) -> list[str]:
        """Detect potential merge conflicts."""
        try:
            # Try merge with no-commit to detect conflicts
            result = safe_subprocess.run(
                ["git", "merge", "--no-commit", "--no-ff", branch],
                capture_output=True,
                text=True,
                cwd=self.repo_path,
                timeout=60,  # Added timeout
            )

            # Abort the test merge
            safe_subprocess.run(
                ["git", "merge", "--abort"],
                capture_output=True,
                cwd=self.repo_path,
                timeout=30,  # Added timeout
            )

            if result.returncode != 0:
                # Parse conflicts from output
                conflicts = []
                for line in result.stdout.split("\n"):
                    if "CONFLICT" in line:
                        conflicts.append(line.strip())
                return conflicts

            return []
        except Exception as e:
            logging.error(f"An error occurred during conflict detection for branch '{branch}': {e}")
            return []

    def _execute_merge(self, branch: str, strategy: str) -> tuple[bool, list[str], str]:
        """Execute git merge."""
        try:
            result = safe_subprocess.run(
                ["git", "merge", f"--strategy={strategy}", branch],
                capture_output=True,
                text=True,
                check=True,
                cwd=self.repo_path,
                timeout=120,  # Added timeout
            )
            logging.info(f"Merge stdout: {result.stdout.strip()}")
            logging.info(f"Merge stderr: {result.stderr.strip()}")

            # Get changed files
            files = self._get_changed_files()

            return True, files, ""
        except (
            safe_subprocess.CalledProcessError
        ) as e:  # Changed to safe_subprocess.CalledProcessError
            return False, [], e.stderr

    def _get_merge_files(self, branch: str) -> list[str]:
        """Get files that would be changed by merge."""
        try:
            result = safe_subprocess.run(
                ["git", "diff", "--name-only", f"HEAD...{branch}"],
                capture_output=True,
                text=True,
                check=True,
                cwd=self.repo_path,
                timeout=30,  # Added timeout
            )
            return result.stdout.strip().split("\n")
        except Exception as e:
            logging.error(f"Failed to get merge files for branch '{branch}': {e}")
            return []

    def _get_changed_files(self) -> list[str]:
        """Get files changed in last commit."""
        try:
            result = safe_subprocess.run(
                ["git", "diff", "--name-only", "HEAD~1"],
                capture_output=True,
                text=True,
                check=True,
                cwd=self.repo_path,
                timeout=30,  # Added timeout
            )
            return result.stdout.strip().split("\n")
        except Exception as e:
            logging.error(f"Failed to get changed files: {e}")
            return []

    def _rollback(self, backup_ref: str) -> bool:
        """Rollback to backup reference."""
        try:
            safe_subprocess.run(
                ["git", "reset", "--hard", backup_ref],
                capture_output=True,
                check=True,
                cwd=self.repo_path,
                timeout=30,  # Added timeout
            )
            return True
        except Exception as e:
            logging.error(f"Failed to rollback to backup ref '{backup_ref}': {e}")
            return False


if __name__ == "__main__":
    merger = SafeMerger()

    # Preview merge
    preview = merger.preview_merge("feature-branch")
    print(f"Preview: {preview}")

    # Safe merge
    result = merger.safe_merge("feature-branch")
    print(f"Result: {result.success}")
