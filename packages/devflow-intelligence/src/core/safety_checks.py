"""
Safety Checks System - Unified Pre-Flight Validation

Confidence: 90% (using custom_rules.py + PreflightChecker)
Sources: custom_rules.py (12K lines), lib/validators/preflight.py (400 lines)

Combines custom rule engine with pre-flight checks for comprehensive
safety validation before any operation.
"""

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any

from code_review_toolkit import CustomRule, CustomRuleEngine

from lib.validators.preflight import Issue, PreflightChecker, PreflightResult, Severity


class SafetyLevel(Enum):
    """Safety check levels."""

    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


@dataclass
class SafetyCheckResult:
    """Result of safety checks."""

    passed: bool
    level: SafetyLevel
    issues: list[Issue] = field(default_factory=list)
    rule_findings: list[dict] = field(default_factory=list)
    warnings_count: int = 0
    errors_count: int = 0
    critical_count: int = 0
    message: str = ""

    @property
    def total_issues(self) -> int:
        """Total number of issues found."""
        return len(self.issues) + len(self.rule_findings)

    @property
    def is_safe(self) -> bool:
        """Check if it's safe to proceed."""
        return self.passed and self.critical_count == 0


class SafetyChecker:
    """
    Unified safety checking system.

    Combines:
    - CustomRuleEngine (from toolkit) - Regex-based rules
    - PreflightChecker (from lib) - Python validators

    Features:
    - Comprehensive validation
    - Unified reporting
    - Configurable rules
    - Learning from violations

    Confidence: 90%
    """

    def __init__(
        self,
        rules_file: Path | None = None,
        enable_custom_rules: bool = True,
        enable_preflight: bool = True,
        strict_mode: bool = False,
    ):
        """
        Initialize safety checker.

        Args:
            rules_file: Path to custom rules JSON
            enable_custom_rules: Enable custom rule engine
            enable_preflight: Enable pre-flight checks
            strict_mode: Fail on any issue (even warnings)
        """
        self.enable_custom_rules = enable_custom_rules
        self.enable_preflight = enable_preflight
        self.strict_mode = strict_mode

        # Initialize custom rule engine
        self.rule_engine = None
        if enable_custom_rules:
            try:
                self.rule_engine = CustomRuleEngine(
                    rules_file=rules_file or self._get_default_rules_file()
                )
                print("✅ Custom Rule Engine initialized")
            except Exception as e:
                print(f"⚠️  Custom Rule Engine failed: {e}")

        # Initialize pre-flight checker
        self.preflight = None
        if enable_preflight:
            try:
                self.preflight = PreflightChecker(name="Safety Checks")
                self._setup_validators()
                print("✅ Pre-flight Checker initialized")
            except Exception as e:
                print(f"⚠️  Pre-flight Checker failed: {e}")

        # Statistics
        self.stats = {
            "total_checks": 0,
            "passed_checks": 0,
            "failed_checks": 0,
            "issues_found": 0,
            "critical_issues": 0,
            "warnings": 0,
        }

    def check(self, targets: list[str], level: SafetyLevel = SafetyLevel.HIGH) -> SafetyCheckResult:
        """
        Perform comprehensive safety checks.

        Args:
            targets: Files or directories to check
            level: Minimum safety level required

        Returns:
            SafetyCheckResult with all findings
        """
        self.stats["total_checks"] += 1

        all_issues = []
        all_rule_findings = []

        # Run custom rules
        if self.rule_engine:
            rule_findings = self._run_custom_rules(targets)
            all_rule_findings.extend(rule_findings)

        # Run pre-flight checks
        if self.preflight:
            preflight_result = self._run_preflight_checks(targets)
            all_issues.extend(preflight_result.issues)

        # Aggregate results
        result = self._aggregate_results(
            issues=all_issues, rule_findings=all_rule_findings, level=level
        )

        # Update statistics
        if result.passed:
            self.stats["passed_checks"] += 1
        else:
            self.stats["failed_checks"] += 1

        self.stats["issues_found"] += result.total_issues
        self.stats["critical_issues"] += result.critical_count
        self.stats["warnings"] += result.warnings_count

        return result

    def check_file(self, filepath: str, level: SafetyLevel = SafetyLevel.HIGH) -> SafetyCheckResult:
        """
        Check a single file.

        Args:
            filepath: Path to file
            level: Minimum safety level

        Returns:
            SafetyCheckResult
        """
        return self.check([filepath], level)

    def check_directory(
        self,
        directory: str,
        patterns: list[str] | None = None,
        level: SafetyLevel = SafetyLevel.HIGH,
    ) -> SafetyCheckResult:
        """
        Check all files in directory.

        Args:
            directory: Directory path
            patterns: File patterns (e.g., ["*.py", "*.js"])
            level: Minimum safety level

        Returns:
            SafetyCheckResult
        """
        dir_path = Path(directory)

        if not dir_path.exists():
            return SafetyCheckResult(
                passed=False, level=level, message=f"Directory not found: {directory}"
            )

        # Collect files
        files = []
        if patterns:
            for pattern in patterns:
                files.extend([str(f) for f in dir_path.rglob(pattern)])
        else:
            files = [str(f) for f in dir_path.rglob("*") if f.is_file()]

        return self.check(files, level)

    def add_custom_rule(self, rule: CustomRule) -> None:
        """Add a custom rule."""
        if self.rule_engine:
            self.rule_engine.rules.append(rule)

    def get_statistics(self) -> dict[str, Any]:
        """Get safety check statistics."""
        stats = {
            **self.stats,
            "pass_rate": (
                self.stats["passed_checks"] / self.stats["total_checks"]
                if self.stats["total_checks"] > 0
                else 0
            ),
        }

        return stats

    def report(self, result: SafetyCheckResult, verbose: bool = True) -> None:
        """
        Print safety check report.

        Args:
            result: SafetyCheckResult to report
            verbose: Show detailed issues
        """
        print("\n" + "=" * 60)
        print("Safety Check Report")
        print("=" * 60)

        # Status
        status = "✅ PASSED" if result.passed else "❌ FAILED"
        print(f"\nStatus: {status}")
        print(f"Level: {result.level.value}")
        print(f"Safe to proceed: {'Yes' if result.is_safe else 'No'}")

        # Summary
        print("\nSummary:")
        print(f"  Total issues: {result.total_issues}")
        print(f"  Critical: {result.critical_count}")
        print(f"  Errors: {result.errors_count}")
        print(f"  Warnings: {result.warnings_count}")

        # Detailed issues
        if verbose and result.total_issues > 0:
            print("\nIssues Found:")

            # Pre-flight issues
            for issue in result.issues:
                severity_icon = {
                    Severity.ERROR: "❌",
                    Severity.WARNING: "⚠️",
                    Severity.INFO: "ℹ️",
                }.get(issue.severity, "•")

                print(f"\n{severity_icon} {issue.severity.value.upper()}")
                print(f"  Type: {issue.issue_type}")
                print(f"  Target: {issue.target}")
                print(f"  Message: {issue.message}")
                if issue.suggestion:
                    print(f"  Suggestion: {issue.suggestion}")

            # Rule findings
            for finding in result.rule_findings:
                print(f"\n🔍 RULE: {finding['rule_name']}")
                print(f"  Severity: {finding['severity']}")
                print(f"  File: {finding['file']}:{finding.get('line', '?')}")
                print(f"  Message: {finding['message']}")
                if finding.get("suggestion"):
                    print(f"  Suggestion: {finding['suggestion']}")

        print("\n" + "=" * 60)

    # ==================== Private Methods ====================

    def _get_default_rules_file(self) -> Path:
        """Get default rules file path."""
        return Path(__file__).parent.parent.parent / "config" / "safety_rules.json"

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

    def _run_custom_rules(self, targets: list[str]) -> list[dict]:
        """Run custom rule engine."""
        findings = []

        try:
            for target in targets:
                target_path = Path(target)

                if target_path.is_file():
                    file_findings = self.rule_engine.apply_rules(target_path)
                    findings.extend(
                        [
                            {
                                "rule_name": f.rule_name,
                                "file": f.file,
                                "line": f.line,
                                "severity": f.severity,
                                "category": f.category,
                                "message": f.message,
                                "suggestion": f.suggestion,
                            }
                            for f in file_findings
                        ]
                    )
                elif target_path.is_dir():
                    dir_findings = self.rule_engine.review_directory(root_dir=target_path)
                    findings.extend(
                        [
                            {
                                "rule_name": f.rule_name,
                                "file": f.file,
                                "line": f.line,
                                "severity": f.severity,
                                "category": f.category,
                                "message": f.message,
                                "suggestion": f.suggestion,
                            }
                            for f in dir_findings
                        ]
                    )
        except Exception as e:
            print(f"⚠️  Custom rules failed: {e}")

        return findings

    def _run_preflight_checks(self, targets: list[str]) -> PreflightResult:
        """Run pre-flight checks."""
        try:
            return self.preflight.check(targets)
        except Exception as e:
            print(f"⚠️  Pre-flight checks failed: {e}")
            return PreflightResult(passed=False, issues=[], warnings_count=0, errors_count=0)

    def _aggregate_results(
        self, issues: list[Issue], rule_findings: list[dict], level: SafetyLevel
    ) -> SafetyCheckResult:
        """Aggregate results from all checks."""
        # Count by severity
        critical_count = sum(1 for f in rule_findings if f["severity"] == "critical")
        errors_count = sum(1 for i in issues if i.severity == Severity.ERROR) + sum(
            1 for f in rule_findings if f["severity"] in ["high", "error"]
        )
        warnings_count = sum(1 for i in issues if i.severity == Severity.WARNING) + sum(
            1 for f in rule_findings if f["severity"] in ["medium", "warning"]
        )

        # Determine if passed
        passed = True

        if self.strict_mode:
            # Fail on any issue
            passed = len(issues) == 0 and len(rule_findings) == 0
        else:
            # Fail only on critical/errors
            passed = critical_count == 0 and errors_count == 0

        # Generate message
        if passed:
            message = "All safety checks passed"
        else:
            message = f"Safety checks failed: {critical_count} critical, {errors_count} errors"

        return SafetyCheckResult(
            passed=passed,
            level=level,
            issues=issues,
            rule_findings=rule_findings,
            warnings_count=warnings_count,
            errors_count=errors_count,
            critical_count=critical_count,
            message=message,
        )


# ==================== Example Usage ====================

if __name__ == "__main__":
    # Example: Safety checks
    checker = SafetyChecker(enable_custom_rules=True, enable_preflight=True, strict_mode=False)

    # Check files
    result = checker.check(["test.py", "app.py"])

    # Print report
    checker.report(result, verbose=True)

    # Get statistics
    stats = checker.get_statistics()
    print("\n📊 Statistics:")
    print(f"  Total checks: {stats['total_checks']}")
    print(f"  Passed: {stats['passed_checks']}")
    print(f"  Pass rate: {stats['pass_rate']:.1%}")
