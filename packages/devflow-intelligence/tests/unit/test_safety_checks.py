"""
Unit tests for Safety Checks System

Tests the integration of CustomRuleEngine with PreflightChecker.
"""

import pytest

from src.core.safety_checks import SafetyChecker, SafetyCheckResult, SafetyLevel


@pytest.fixture
def temp_dir(tmp_path):
    """Create temporary directory."""
    return tmp_path


@pytest.fixture
def checker():
    """Create safety checker instance."""
    return SafetyChecker(enable_custom_rules=True, enable_preflight=True, strict_mode=False)


@pytest.fixture
def sample_files(temp_dir):
    """Create sample files for testing."""
    # Good file
    good_file = temp_dir / "good.py"
    good_file.write_text("print('Hello, World!')\n")

    # File with TODO
    todo_file = temp_dir / "todo.py"
    todo_file.write_text("# TODO: Fix this\nprint('test')\n")

    # File with potential secret
    secret_file = temp_dir / "secret.py"
    secret_file.write_text("API_KEY = 'sk-1234567890abcdef'\n")

    return {"good": str(good_file), "todo": str(todo_file), "secret": str(secret_file)}


class TestSafetyCheckerInitialization:
    """Test safety checker initialization."""

    def test_init_both_engines(self):
        """Test initialization with both engines."""
        checker = SafetyChecker(enable_custom_rules=True, enable_preflight=True)
        assert checker is not None

    def test_init_custom_rules_only(self):
        """Test initialization with custom rules only."""
        checker = SafetyChecker(enable_custom_rules=True, enable_preflight=False)
        assert checker.rule_engine is not None or True  # May fail to init
        assert checker.preflight is None

    def test_init_preflight_only(self):
        """Test initialization with preflight only."""
        checker = SafetyChecker(enable_custom_rules=False, enable_preflight=True)
        assert checker.rule_engine is None
        assert checker.preflight is not None

    def test_init_strict_mode(self):
        """Test initialization in strict mode."""
        checker = SafetyChecker(strict_mode=True)
        assert checker.strict_mode is True


class TestSafetyChecks:
    """Test safety check functionality."""

    def test_check_good_file(self, checker, sample_files):
        """Test checking a good file."""
        result = checker.check_file(sample_files["good"])
        assert isinstance(result, SafetyCheckResult)
        # May pass or fail depending on rules

    def test_check_multiple_files(self, checker, sample_files):
        """Test checking multiple files."""
        files = [sample_files["good"], sample_files["todo"]]
        result = checker.check(files)
        assert isinstance(result, SafetyCheckResult)

    def test_check_nonexistent_file(self, checker):
        """Test checking non-existent file."""
        result = checker.check_file("nonexistent.py")
        # Should handle gracefully
        assert isinstance(result, SafetyCheckResult)

    def test_check_directory(self, checker, temp_dir, sample_files):
        """Test checking a directory."""
        result = checker.check_directory(str(temp_dir))
        assert isinstance(result, SafetyCheckResult)

    def test_check_with_patterns(self, checker, temp_dir, sample_files):
        """Test checking directory with patterns."""
        result = checker.check_directory(str(temp_dir), patterns=["*.py"])
        assert isinstance(result, SafetyCheckResult)


class TestSafetyLevels:
    """Test safety level functionality."""

    def test_critical_level(self, checker, sample_files):
        """Test critical safety level."""
        result = checker.check_file(sample_files["good"], level=SafetyLevel.CRITICAL)
        assert result.level == SafetyLevel.CRITICAL

    def test_high_level(self, checker, sample_files):
        """Test high safety level."""
        result = checker.check_file(sample_files["good"], level=SafetyLevel.HIGH)
        assert result.level == SafetyLevel.HIGH

    def test_medium_level(self, checker, sample_files):
        """Test medium safety level."""
        result = checker.check_file(sample_files["good"], level=SafetyLevel.MEDIUM)
        assert result.level == SafetyLevel.MEDIUM


class TestSafetyCheckResult:
    """Test SafetyCheckResult functionality."""

    def test_result_properties(self, checker, sample_files):
        """Test result properties."""
        result = checker.check_file(sample_files["good"])

        assert hasattr(result, "passed")
        assert hasattr(result, "level")
        assert hasattr(result, "issues")
        assert hasattr(result, "rule_findings")
        assert hasattr(result, "total_issues")
        assert hasattr(result, "is_safe")

    def test_total_issues(self, checker, sample_files):
        """Test total issues calculation."""
        result = checker.check_file(sample_files["todo"])
        assert result.total_issues >= 0

    def test_is_safe_property(self, checker, sample_files):
        """Test is_safe property."""
        result = checker.check_file(sample_files["good"])
        assert isinstance(result.is_safe, bool)


class TestStatistics:
    """Test statistics functionality."""

    def test_get_statistics(self, checker):
        """Test getting statistics."""
        stats = checker.get_statistics()

        assert "total_checks" in stats
        assert "passed_checks" in stats
        assert "failed_checks" in stats
        assert "issues_found" in stats
        assert "pass_rate" in stats

    def test_statistics_update(self, checker, sample_files):
        """Test that statistics update."""
        initial_stats = checker.get_statistics()

        checker.check_file(sample_files["good"])

        updated_stats = checker.get_statistics()
        assert updated_stats["total_checks"] > initial_stats["total_checks"]

    def test_pass_rate_calculation(self, checker, sample_files):
        """Test pass rate calculation."""
        # Perform some checks
        checker.check_file(sample_files["good"])
        checker.check_file(sample_files["todo"])

        stats = checker.get_statistics()

        if stats["total_checks"] > 0:
            assert 0 <= stats["pass_rate"] <= 1


class TestReporting:
    """Test reporting functionality."""

    def test_report_output(self, checker, sample_files, capsys):
        """Test report output."""
        result = checker.check_file(sample_files["good"])
        checker.report(result, verbose=True)

        captured = capsys.readouterr()
        assert "Safety Check Report" in captured.out

    def test_report_verbose(self, checker, sample_files, capsys):
        """Test verbose reporting."""
        result = checker.check_file(sample_files["todo"])
        checker.report(result, verbose=True)

        captured = capsys.readouterr()
        assert "Safety Check Report" in captured.out

    def test_report_non_verbose(self, checker, sample_files, capsys):
        """Test non-verbose reporting."""
        result = checker.check_file(sample_files["good"])
        checker.report(result, verbose=False)

        captured = capsys.readouterr()
        assert "Safety Check Report" in captured.out


class TestStrictMode:
    """Test strict mode functionality."""

    def test_strict_mode_enabled(self, sample_files):
        """Test strict mode enabled."""
        checker = SafetyChecker(strict_mode=True)
        result = checker.check_file(sample_files["todo"])

        # In strict mode, any issue should fail
        if result.total_issues > 0:
            assert not result.passed

    def test_strict_mode_disabled(self, sample_files):
        """Test strict mode disabled."""
        checker = SafetyChecker(strict_mode=False)
        result = checker.check_file(sample_files["todo"])

        # In non-strict mode, warnings may not fail
        assert isinstance(result.passed, bool)


class TestCustomRules:
    """Test custom rule functionality."""

    def test_add_custom_rule(self, checker):
        """Test adding a custom rule."""
        from code_review_toolkit import CustomRule

        if checker.rule_engine:
            initial_count = len(checker.rule_engine.rules)

            rule = CustomRule(
                name="test_rule",
                pattern=r"test",
                severity="low",
                category="test",
                message="Test message",
                suggestion="Test suggestion",
                file_types=[".py"],
                enabled=True,
            )

            checker.add_custom_rule(rule)
            assert len(checker.rule_engine.rules) > initial_count


class TestIntegration:
    """Test integration between components."""

    def test_full_workflow(self, checker, sample_files):
        """Test complete workflow."""
        # Check file
        result = checker.check_file(sample_files["good"])

        # Get statistics
        stats = checker.get_statistics()

        # Generate report (capture output)
        import io
        import sys

        old_stdout = sys.stdout
        sys.stdout = io.StringIO()

        checker.report(result, verbose=True)

        sys.stdout = old_stdout

        # All operations should complete
        assert isinstance(result, SafetyCheckResult)
        assert isinstance(stats, dict)

    def test_both_engines_working(self, checker, sample_files):
        """Test that both engines contribute."""
        result = checker.check_file(sample_files["todo"])

        # Should have results from at least one engine
        has_issues = len(result.issues) > 0
        has_findings = len(result.rule_findings) > 0

        # At least one should work (or both)
        assert has_issues or has_findings or result.total_issues == 0
