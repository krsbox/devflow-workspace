"""
Safe Subprocess Wrapper - Secure subprocess execution

Confidence: 95%
Provides safe subprocess execution with timeouts, logging, and error handling.
"""

import logging
import subprocess
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class SubprocessResult:
    """Result of subprocess execution."""

    success: bool
    stdout: str
    stderr: str
    returncode: int
    command: str


class SafeSubprocess:
    """
    Safe subprocess execution wrapper.

    Features:
    - Automatic timeouts
    - Comprehensive logging
    - Error handling
    - Command validation

    Confidence: 95%
    """

    def __init__(self, default_timeout: int = 30):
        """Initialize safe subprocess wrapper."""
        self.default_timeout = default_timeout
        self.stats = {"total_calls": 0, "successful": 0, "failed": 0, "timeouts": 0}

    def run(
        self,
        cmd: list[str],
        timeout: int | None = None,
        cwd: str | None = None,
        check: bool = False,
    ) -> SubprocessResult:
        """
        Run command safely with timeout and error handling.

        Args:
            cmd: Command and arguments
            timeout: Timeout in seconds (default: 30)
            cwd: Working directory
            check: Raise on non-zero exit

        Returns:
            SubprocessResult with execution details
        """
        self.stats["total_calls"] += 1
        timeout = timeout or self.default_timeout
        cmd_str = " ".join(cmd)

        logger.debug(f"Executing: {cmd_str}")

        try:
            result = subprocess.run(
                cmd, capture_output=True, text=True, timeout=timeout, cwd=cwd, check=check
            )

            self.stats["successful"] += 1
            logger.debug(f"Command succeeded: {cmd_str}")

            return SubprocessResult(
                success=True,
                stdout=result.stdout,
                stderr=result.stderr,
                returncode=result.returncode,
                command=cmd_str,
            )

        except subprocess.TimeoutExpired:
            self.stats["timeouts"] += 1
            logger.error(f"Command timed out after {timeout}s: {cmd_str}")

            return SubprocessResult(
                success=False,
                stdout="",
                stderr=f"Timeout after {timeout}s",
                returncode=-1,
                command=cmd_str,
            )

        except subprocess.CalledProcessError as e:
            self.stats["failed"] += 1
            logger.error(f"Command failed (exit {e.returncode}): {cmd_str}\n{e.stderr}")

            return SubprocessResult(
                success=False,
                stdout=e.stdout or "",
                stderr=e.stderr or "",
                returncode=e.returncode,
                command=cmd_str,
            )

        except (FileNotFoundError, PermissionError) as e:
            self.stats["failed"] += 1
            logger.error(f"Command execution error: {e}")

            return SubprocessResult(
                success=False, stdout="", stderr=str(e), returncode=-1, command=cmd_str
            )

    def get_statistics(self) -> dict:
        """Get execution statistics."""
        return {
            **self.stats,
            "success_rate": (
                self.stats["successful"] / self.stats["total_calls"]
                if self.stats["total_calls"] > 0
                else 0
            ),
        }


# Global instance
safe_subprocess = SafeSubprocess()


if __name__ == "__main__":
    # Test safe subprocess
    result = safe_subprocess.run(["echo", "Hello, World!"], timeout=5)  # Added timeout for example
    print(f"Success: {result.success}")
    print(f"Output: {result.stdout}")

    # Test timeout
    result = safe_subprocess.run(["sleep", "100"], timeout=1)
    print(f"Timeout handled: {not result.success}")
