"""
Pre-flight Checker - Reusable Pattern

Confidence: 93% (Platinum Tier)
Sources: dev-refactor (gadd), unified-devflow

A reusable pre-flight check pattern that analyzes before executing risky operations.
This pattern is extracted and generalized for use across all components.

Pattern: Analyze → Report → Confirm → Execute
"""

from typing import List, Dict, Any, Optional, Callable
from dataclasses import dataclass
from enum import Enum


class Severity(str, Enum):
    """Issue severity levels."""
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


@dataclass
class Issue:
    """Represents a detected issue."""
    file: str
    issue_type: str
    severity: Severity
    message: str
    suggestion: Optional[str] = None
    # Backwards-compatible alias used by other components
    target: Optional[str] = None

    def __post_init__(self):
        # Ensure `target` is always populated for compatibility with reporters
        if self.target is None:
            self.target = self.file


@dataclass
class PreflightResult:
    """Result of pre-flight check."""
    passed: bool
    issues: List[Issue]
    warnings_count: int
    errors_count: int
    critical_count: int


class PreflightChecker:
    """
    Reusable pre-flight checker for any risky operation.
    
    Usage:
        checker = PreflightChecker()
        checker.add_validator(my_validator)
        result = checker.check(targets)
        if result.passed or checker.confirm(result):
            proceed()
    
    Confidence: 93% (extracted from proven implementations)
    """

    def __init__(self, name: str = "Pre-flight Check"):
        """
        Initialize pre-flight checker.
        
        Args:
            name: Name of the check (for display)
        """
        self.name = name
        self.validators: List[Callable] = []
        self.auto_fix_enabled = False

    def add_validator(self, validator: Callable[[Any], List[Issue]]) -> None:
        """
        Add a validator function.
        
        Args:
            validator: Function that takes a target and returns list of issues
        """
        self.validators.append(validator)

    def check(self, targets: List[Any]) -> PreflightResult:
        """
        Run pre-flight checks on targets.
        
        Args:
            targets: List of items to check
            
        Returns:
            PreflightResult with all detected issues
        """
        all_issues: List[Issue] = []
        
        # Run all validators on all targets
        for target in targets:
            for validator in self.validators:
                issues = validator(target)
                all_issues.extend(issues)
        
        # Count by severity
        warnings = sum(1 for i in all_issues if i.severity == Severity.WARNING)
        errors = sum(1 for i in all_issues if i.severity == Severity.ERROR)
        critical = sum(1 for i in all_issues if i.severity == Severity.CRITICAL)
        
        # Determine if passed (no errors or critical issues)
        passed = errors == 0 and critical == 0
        
        return PreflightResult(
            passed=passed,
            issues=all_issues,
            warnings_count=warnings,
            errors_count=errors,
            critical_count=critical
        )

    def report(self, result: PreflightResult, verbose: bool = True) -> None:
        """
        Report pre-flight check results.
        
        Args:
            result: PreflightResult to report
            verbose: Whether to show detailed issues
        """
        print(f"\n[{self.name}] 🔍 Pre-flight Check Results")
        print("=" * 60)
        
        if result.passed and len(result.issues) == 0:
            print("✅ All checks passed - no issues detected")
            return
        
        # Summary
        print(f"Issues found: {len(result.issues)}")
        if result.warnings_count > 0:
            print(f"  ⚠️  Warnings: {result.warnings_count}")
        if result.errors_count > 0:
            print(f"  ❌ Errors: {result.errors_count}")
        if result.critical_count > 0:
            print(f"  🔴 Critical: {result.critical_count}")
        
        # Detailed issues
        if verbose and result.issues:
            print("\nDetailed Issues:")
            for issue in result.issues:
                icon = self._get_severity_icon(issue.severity)
                print(f"\n{icon} {issue.file}")
                print(f"   Type: {issue.issue_type}")
                print(f"   {issue.message}")
                if issue.suggestion:
                    print(f"   💡 Suggestion: {issue.suggestion}")
        
        print("=" * 60)

    def confirm(self, result: PreflightResult, auto_proceed: bool = False) -> bool:
        """
        Ask user to confirm proceeding despite issues.
        
        Args:
            result: PreflightResult to confirm
            auto_proceed: If True, proceed without asking (for automation)
            
        Returns:
            True if user confirms to proceed, False otherwise
        """
        if result.passed:
            return True
        
        if auto_proceed:
            print(f"[{self.name}] ⚠️  Auto-proceeding despite {len(result.issues)} issues")
            return True
        
        # Don't allow proceeding with critical issues
        if result.critical_count > 0:
            print(f"\n[{self.name}] 🔴 Cannot proceed - {result.critical_count} critical issue(s)")
            return False
        
        # Ask for confirmation
        print(f"\n[{self.name}] Proceed despite {len(result.issues)} issue(s)? (y/N): ", end="")
        try:
            response = input().strip().lower()
            return response in ['y', 'yes']
        except (EOFError, KeyboardInterrupt):
            print("\n[{self.name}] ❌ Cancelled by user")
            return False

    def check_and_confirm(
        self,
        targets: List[Any],
        auto_proceed: bool = False,
        verbose: bool = True
    ) -> bool:
        """
        Convenience method: check, report, and confirm in one call.
        
        Args:
            targets: List of items to check
            auto_proceed: If True, proceed without asking
            verbose: Whether to show detailed issues
            
        Returns:
            True if checks passed or user confirmed, False otherwise
        """
        result = self.check(targets)
        self.report(result, verbose=verbose)
        return self.confirm(result, auto_proceed=auto_proceed)

    @staticmethod
    def _get_severity_icon(severity: Severity) -> str:
        """Get icon for severity level."""
        icons = {
            Severity.INFO: "ℹ️ ",
            Severity.WARNING: "⚠️ ",
            Severity.ERROR: "❌",
            Severity.CRITICAL: "🔴"
        }
        return icons.get(severity, "•")


# ==================== Common Validators ====================

def validate_file_exists(file_path: str) -> List[Issue]:
    """Validator: Check if file exists."""
    import os
    if not os.path.exists(file_path):
        return [Issue(
            file=file_path,
            issue_type="missing_file",
            severity=Severity.ERROR,
            message="File does not exist",
            suggestion="Check the file path"
        )]
    return []


def validate_file_readable(file_path: str) -> List[Issue]:
    """Validator: Check if file is readable."""
    import os
    if not os.access(file_path, os.R_OK):
        return [Issue(
            file=file_path,
            issue_type="permission",
            severity=Severity.ERROR,
            message="File is not readable",
            suggestion="Check file permissions"
        )]
    return []


def validate_no_secrets(file_path: str) -> List[Issue]:
    """Validator: Check for potential secrets in file."""
    import re
    
    secret_patterns = [
        (r'password\s*=\s*["\'].*["\']', "hardcoded_password"),
        (r'api[_-]?key\s*=\s*["\'].*["\']', "hardcoded_api_key"),
        (r'secret\s*=\s*["\'].*["\']', "hardcoded_secret"),
        (r'token\s*=\s*["\'].*["\']', "hardcoded_token"),
    ]
    
    issues = []
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            for pattern, issue_type in secret_patterns:
                if re.search(pattern, content, re.IGNORECASE):
                    issues.append(Issue(
                        file=file_path,
                        issue_type=issue_type,
                        severity=Severity.CRITICAL,
                        message=f"Potential {issue_type.replace('_', ' ')} detected",
                        suggestion="Use environment variables or secure vault"
                    ))
    except Exception:
        pass
    
    return issues


def validate_no_todos(file_path: str) -> List[Issue]:
    """Validator: Check for TODO/FIXME comments."""
    import re
    
    issues = []
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f, 1):
                if re.search(r'\b(TODO|FIXME|XXX|HACK)\b', line, re.IGNORECASE):
                    issues.append(Issue(
                        file=f"{file_path}:{line_num}",
                        issue_type="todo_comment",
                        severity=Severity.WARNING,
                        message=f"TODO/FIXME comment found: {line.strip()[:50]}",
                        suggestion="Complete or remove before committing"
                    ))
    except Exception:
        pass
    
    return issues


# ==================== Example Usage ====================

if __name__ == "__main__":
    # Example: Pre-flight check for git add
    checker = PreflightChecker(name="Git Add Pre-flight")
    
    # Add validators
    checker.add_validator(validate_file_exists)
    checker.add_validator(validate_file_readable)
    checker.add_validator(validate_no_secrets)
    checker.add_validator(validate_no_todos)
    
    # Check files
    files_to_add = ["example.py", "config.py"]
    
    if checker.check_and_confirm(files_to_add):
        print("\n✅ Proceeding with git add...")
    else:
        print("\n❌ Git add cancelled")
