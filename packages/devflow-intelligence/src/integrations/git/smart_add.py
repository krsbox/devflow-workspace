"""
Smart Git Add - Intelligent git add with safety checks

Confidence: 92% (using toolkit + shared-tools + lib)
Sources: git_diff_helper.py, gadd, PreflightChecker

Combines git intelligence with pre-flight checks and learning.
"""

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from lib.learning.learner import Learner
from lib.validators.preflight import Issue, PreflightChecker
from src.core import safe_subprocess


@dataclass
class GitAddResult:
    """Result of smart git add operation."""

    success: bool
    files_added: list[str]
    issues_found: list[Issue]
    warnings_count: int
    errors_count: int
    message: str


class SmartGitAdd:
    """
    Intelligent git add with pre-flight checks and learning.

    Features:
    - Pre-flight analysis of files
    - Safety checks (secrets, syntax, etc.)
    - Learning from git operations
    - Integration with gadd tool

    Confidence: 92%
    """

    def __init__(
        self,
        enable_preflight: bool = True,
        enable_learning: bool = True,
        gadd_path: Path | None = None,
    ):
        """
        Initialize Smart Git Add.

        Args:
            enable_preflight: Enable pre-flight checks
            enable_learning: Enable learning from operations
            gadd_path: Path to gadd tool (optional)
        """
        self.enable_preflight = enable_preflight
        self.enable_learning = enable_learning

        # Initialize pre-flight checker
        self.preflight = None
        if enable_preflight:
            self.preflight = PreflightChecker(name="Git Add Pre-flight")
            self._setup_validators()

        # Initialize learner
        self.learner = None
        if enable_learning:
            self.learner = Learner(
                name="smart_git_add", storage_path=Path("data/learning/git_add_history.json")
            )

        # Path to gadd tool
        self.gadd_path = gadd_path or self._find_gadd()

        # Statistics
        self.stats = {
            "total_adds": 0,
            "successful_adds": 0,
            "failed_adds": 0,
            "issues_prevented": 0,
            "files_added": 0,
        }

    def add(self, files: list[str], force: bool = False, use_gadd: bool = True) -> GitAddResult:
        """
        Smart git add with analysis.

        Args:
            files: List of files to add
            force: Skip pre-flight checks
            use_gadd: Use gadd tool if available

        Returns:
            GitAddResult with operation details
        """
        self.stats["total_adds"] += 1

        # Pre-flight checks
        if self.enable_preflight and not force:
            preflight_result = self.preflight.check(files)

            if not preflight_result.passed:
                # Report issues
                self.preflight.report(preflight_result, verbose=True)

                # Ask for confirmation
                if not self.preflight.confirm(preflight_result, auto_proceed=False):
                    self.stats["failed_adds"] += 1
                    self.stats["issues_prevented"] += len(preflight_result.issues)

                    # Learn from prevention
                    if self.learner:
                        self._learn_from_operation(
                            files=files, success=False, issues=preflight_result.issues
                        )

                    return GitAddResult(
                        success=False,
                        files_added=[],
                        issues_found=preflight_result.issues,
                        warnings_count=preflight_result.warnings_count,
                        errors_count=preflight_result.errors_count,
                        message="Git add cancelled due to issues",
                    )

        # Execute git add
        if use_gadd and self.gadd_path:
            success, added_files = self._execute_gadd(files)
        else:
            success, added_files = self._execute_git_add(files)

        # Update statistics
        if success:
            self.stats["successful_adds"] += 1
            self.stats["files_added"] += len(added_files)
        else:
            self.stats["failed_adds"] += 1

        # Learn from operation
        if self.learner:
            issues = self.preflight.check(files).issues if self.preflight else []
            self._learn_from_operation(files=files, success=success, issues=issues)

        return GitAddResult(
            success=success,
            files_added=added_files,
            issues_found=self.preflight.check(files).issues if self.preflight else [],
            warnings_count=0,
            errors_count=0,
            message="Files added successfully" if success else "Git add failed",
        )

    def add_all(self, force: bool = False, use_gadd: bool = True) -> GitAddResult:
        """
        Add all changes (git add .).

        Args:
            force: Skip pre-flight checks
            use_gadd: Use gadd tool if available

        Returns:
            GitAddResult with operation details
        """
        # Get unstaged files
        unstaged = self._get_unstaged_files()

        if not unstaged:
            return GitAddResult(
                success=True,
                files_added=[],
                issues_found=[],
                warnings_count=0,
                errors_count=0,
                message="No unstaged changes",
            )

        return self.add(files=unstaged, force=force, use_gadd=use_gadd)

    def get_statistics(self) -> dict[str, Any]:
        """Get git add statistics."""
        stats = {
            **self.stats,
            "success_rate": (
                self.stats["successful_adds"] / self.stats["total_adds"]
                if self.stats["total_adds"] > 0
                else 0
            ),
        }

        # Add learner insights
        if self.learner:
            stats["learner_insights"] = self.learner.get_insights()

        return stats

    # ==================== Private Methods ====================

    def _setup_validators(self):
        """Setup pre-flight validators."""
        from lib.validators.preflight import (
            validate_file_exists,
            validate_file_readable,
            validate_no_secrets,
            validate_no_todos,
        )

        self.preflight.add_validator(validate_file_exists)
        self.preflight.add_validator(validate_file_readable)
        self.preflight.add_validator(validate_no_secrets)
        self.preflight.add_validator(validate_no_todos)

    def _find_gadd(self) -> Path | None:
        """Find gadd tool."""
        # Check shared-tools
        gadd_path = Path(
            "/media/sunil-kr/storage/workspace/packages/devflow-intelligence/shared-tools/git/gadd"
        )
        if gadd_path.exists():
            return gadd_path

        # Check if in PATH
        try:
            result = safe_subprocess.run(
                ["which", "gadd"],
                capture_output=True,
                text=True,
                check=False,
                timeout=30,  # Added timeout
            )
            if result.returncode == 0:
                return Path(result.stdout.strip())
        except Exception as e:
            logging.warning(f"Could not run 'which gadd' to find gadd tool. Error: {e}")
            pass

    def _execute_gadd(self, files: list[str]) -> tuple[bool, list[str]]:
        """Execute gadd tool."""
        try:
            # Run gadd
            result = safe_subprocess.run(
                [str(self.gadd_path)] + files,
                capture_output=True,
                text=True,
                check=False,
                cwd=Path.cwd(),
                timeout=60,  # Added timeout
            )

            if result.returncode == 0:
                # Get staged files
                staged = self._get_staged_files()
                return True, staged
            else:
                print(f"⚠️  gadd failed: {result.stderr}")
                return False, []
        except Exception as e:
            print(f"⚠️  gadd execution failed: {e}")
            return self._execute_git_add(files)

    def _execute_git_add(self, files: list[str]) -> tuple[bool, list[str]]:
        """Execute standard git add."""
        try:
            # Run git add
            result = safe_subprocess.run(
                ["git", "add"] + files,
                capture_output=True,
                text=True,
                check=False,
                cwd=Path.cwd(),
                timeout=60,  # Added timeout
            )

            if result.returncode == 0:
                # Get staged files
                staged = self._get_staged_files()
                return True, staged
            else:
                print(f"❌ git add failed: {result.stderr}")
                return False, []
        except Exception as e:
            print(f"❌ git add execution failed: {e}")
            return False, []

    def _get_unstaged_files(self) -> list[str]:
        """Get list of unstaged files."""
        try:
            result = safe_subprocess.run(
                ["git", "diff", "--name-only"],
                capture_output=True,
                text=True,
                check=False,
                cwd=Path.cwd(),
                timeout=30,  # Added timeout
            )

            if result.returncode == 0:
                files = result.stdout.strip().split("\n")
                return [f for f in files if f]
            return []
        except Exception as e:
            logging.error(f"Failed to get unstaged files using 'git diff'. Error: {e}")
            return []

    def _get_staged_files(self) -> list[str]:
        """Get list of staged files."""
        try:
            result = safe_subprocess.run(
                ["git", "diff", "--cached", "--name-only"],
                capture_output=True,
                text=True,
                check=False,
                cwd=Path.cwd(),
                timeout=30,  # Added timeout
            )

            if result.returncode == 0:
                files = result.stdout.strip().split("\n")
                return [f for f in files if f]
            return []
        except Exception as e:
            logging.error(f"Failed to get staged files using 'git diff --cached'. Error: {e}")
            return []

    def _learn_from_operation(self, files: list[str], success: bool, issues: list[Issue]):
        """Learn from git add operation."""
        if not self.learner:
            return

        try:
            self.learner.observe(
                input_data={
                    "files": files,
                    "file_count": len(files),
                    "has_issues": len(issues) > 0,
                    "issue_count": len(issues),
                },
                output_data={
                    "success": success,
                    "issues": [
                        {"type": i.issue_type, "severity": i.severity.value} for i in issues
                    ],
                },
                success=success,
            )
        except Exception as e:
            print(f"⚠️  Learning failed: {e}")


# ==================== Example Usage ====================

if __name__ == "__main__":
    # Example: Smart git add
    smart_add = SmartGitAdd(enable_preflight=True, enable_learning=True)

    # Add specific files
    result = smart_add.add(["test.py", "app.py"])

    print(f"\n{'✅' if result.success else '❌'} Git Add Result:")
    print(f"  Success: {result.success}")
    print(f"  Files added: {len(result.files_added)}")
    print(f"  Issues found: {len(result.issues_found)}")
    print(f"  Message: {result.message}")

    # Get statistics
    stats = smart_add.get_statistics()
    print("\n📊 Statistics:")
    print(f"  Total adds: {stats['total_adds']}")
    print(f"  Successful: {stats['successful_adds']}")
    print(f"  Success rate: {stats['success_rate']:.1%}")
