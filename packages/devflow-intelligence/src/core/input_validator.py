"""
Input Validator - Comprehensive input validation

Confidence: 95%
Validates all user inputs before processing.
"""

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class ValidationResult:
    """Result of validation."""

    valid: bool
    errors: list[str]
    sanitized_value: Any = None


class InputValidator:
    """
    Comprehensive input validation.

    Features:
    - Type validation
    - Range validation
    - Pattern validation
    - Path sanitization

    Confidence: 95%
    """

    @staticmethod
    def validate_string(
        value: Any,
        min_length: int = 0,
        max_length: int = 10000,
        pattern: str | None = None,
        allowed_chars: str | None = None,
    ) -> ValidationResult:
        """Validate string input."""
        errors = []

        if not isinstance(value, str):
            return ValidationResult(False, [f"Expected string, got {type(value).__name__}"])

        if len(value) < min_length:
            errors.append(f"String too short (min: {min_length})")

        if len(value) > max_length:
            errors.append(f"String too long (max: {max_length})")

        if pattern and not re.match(pattern, value):
            errors.append(f"String doesn't match pattern: {pattern}")

        if allowed_chars:
            invalid = set(value) - set(allowed_chars)
            if invalid:
                errors.append(f"Invalid characters: {invalid}")

        return ValidationResult(
            valid=len(errors) == 0,
            errors=errors,
            sanitized_value=value.strip() if len(errors) == 0 else None,
        )

    @staticmethod
    def validate_number(
        value: Any,
        min_value: int | float | None = None,
        max_value: int | float | None = None,
        expected_type: type = float,
    ) -> ValidationResult:
        """Validate numeric input."""
        errors = []

        if not isinstance(value, (int, float)):
            try:
                value = expected_type(value)
            except (ValueError, TypeError):
                return ValidationResult(False, [f"Cannot convert to {expected_type.__name__}"])

        if min_value is not None and value < min_value:
            errors.append(f"Value {value} below minimum {min_value}")

        if max_value is not None and value > max_value:
            errors.append(f"Value {value} above maximum {max_value}")

        return ValidationResult(
            valid=len(errors) == 0,
            errors=errors,
            sanitized_value=value if len(errors) == 0 else None,
        )

    @staticmethod
    def validate_path(
        value: Any,
        must_exist: bool = False,
        must_be_file: bool = False,
        must_be_dir: bool = False,
        base_dir: Path | None = None,
    ) -> ValidationResult:
        """Validate and sanitize file path."""
        errors = []

        if not isinstance(value, (str, Path)):
            return ValidationResult(False, [f"Expected path, got {type(value).__name__}"])

        try:
            path = Path(value).resolve()
        except (ValueError, OSError) as e:
            return ValidationResult(False, [f"Invalid path: {e}"])

        # Check for path traversal
        if base_dir:
            base_resolved = base_dir.resolve()
            if not str(path).startswith(str(base_resolved)):
                errors.append(f"Path traversal detected: {path} not in {base_dir}")

        if must_exist and not path.exists():
            errors.append(f"Path does not exist: {path}")

        if must_be_file and path.exists() and not path.is_file():
            errors.append(f"Path is not a file: {path}")

        if must_be_dir and path.exists() and not path.is_dir():
            errors.append(f"Path is not a directory: {path}")

        return ValidationResult(
            valid=len(errors) == 0,
            errors=errors,
            sanitized_value=path if len(errors) == 0 else None,
        )

    @staticmethod
    def validate_list(
        value: Any, min_length: int = 0, max_length: int = 1000, item_type: type | None = None
    ) -> ValidationResult:
        """Validate list input."""
        errors = []

        if not isinstance(value, list):
            return ValidationResult(False, [f"Expected list, got {type(value).__name__}"])

        if len(value) < min_length:
            errors.append(f"List too short (min: {min_length})")

        if len(value) > max_length:
            errors.append(f"List too long (max: {max_length})")

        if item_type:
            for i, item in enumerate(value):
                if not isinstance(item, item_type):
                    errors.append(
                        f"Item {i} is {type(item).__name__}, expected {item_type.__name__}"
                    )

        return ValidationResult(
            valid=len(errors) == 0,
            errors=errors,
            sanitized_value=value if len(errors) == 0 else None,
        )

    @staticmethod
    def validate_dict(
        value: Any,
        required_keys: list[str] | None = None,
        optional_keys: list[str] | None = None,
    ) -> ValidationResult:
        """Validate dictionary input."""
        errors = []

        if not isinstance(value, dict):
            return ValidationResult(False, [f"Expected dict, got {type(value).__name__}"])

        if required_keys:
            missing = set(required_keys) - set(value.keys())
            if missing:
                errors.append(f"Missing required keys: {missing}")

        if optional_keys is not None:
            allowed = set(required_keys or []) | set(optional_keys)
            extra = set(value.keys()) - allowed
            if extra:
                errors.append(f"Unexpected keys: {extra}")

        return ValidationResult(
            valid=len(errors) == 0,
            errors=errors,
            sanitized_value=value if len(errors) == 0 else None,
        )


if __name__ == "__main__":
    validator = InputValidator()

    # Test string validation
    result = validator.validate_string("test", min_length=2, max_length=10)
    print(f"String valid: {result.valid}")

    # Test path validation
    result = validator.validate_path("/tmp/test.txt")
    print(f"Path valid: {result.valid}")

    # Test number validation
    result = validator.validate_number(42, min_value=0, max_value=100)
    print(f"Number valid: {result.valid}")
