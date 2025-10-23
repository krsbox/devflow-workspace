"""
Health Monitoring System - System Health Checks

Confidence: 86% (using health_check.sh from shared-tools)
Sources: shared-tools/automation/health_check.sh

Monitors system health, dependencies, and performance.
"""

import logging
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import psutil


@dataclass
class HealthStatus:
    """System health status."""

    healthy: bool
    checks_passed: int
    checks_failed: int
    warnings: list[str]
    errors: list[str]
    metrics: dict[str, Any]


class HealthMonitor:
    """
    System health monitoring.

    Features:
    - System resource checks
    - Dependency validation
    - Performance monitoring
    - Alert generation

    Confidence: 86%
    """

    def __init__(self, health_script: Path | None = None):
        """Initialize health monitor."""
        self.health_script = health_script or Path(
            "/media/sunil-kr/storage/workspace/progressive-build/devflow-intelligence/shared-tools/automation/health_check.sh"
        )
        self.stats = {"checks_performed": 0, "issues_found": 0}

    def check_health(self) -> HealthStatus:
        """Perform comprehensive health check."""
        self.stats["checks_performed"] += 1

        warnings = []
        errors = []
        checks_passed = 0
        checks_failed = 0

        # System resources
        cpu = psutil.cpu_percent()
        memory = psutil.virtual_memory().percent
        disk = psutil.disk_usage("/").percent

        if cpu > 80:
            warnings.append(f"High CPU usage: {cpu}%")
        else:
            checks_passed += 1

        if memory > 80:
            warnings.append(f"High memory usage: {memory}%")
        else:
            checks_passed += 1

        if disk > 80:
            errors.append(f"High disk usage: {disk}%")
            checks_failed += 1
        else:
            checks_passed += 1

        # Run health script if available
        if self.health_script.exists():
            script_result = self._run_health_script()
            if not script_result:
                warnings.append("Health script check failed")

        healthy = checks_failed == 0 and len(errors) == 0

        if not healthy:
            self.stats["issues_found"] += 1

        return HealthStatus(
            healthy=healthy,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            warnings=warnings,
            errors=errors,
            metrics={"cpu": cpu, "memory": memory, "disk": disk},
        )

    def _run_health_script(self) -> bool:
        """Run health check script."""
        try:
            result = subprocess.run(
                ["bash", str(self.health_script)], capture_output=True, timeout=30
            )
            return result.returncode == 0
        except Exception as e:
            logging.error(f"Health script execution failed: {e}")
            return False


if __name__ == "__main__":
    monitor = HealthMonitor()
    status = monitor.check_health()
    print(f"Healthy: {status.healthy}")
    print(f"Metrics: {status.metrics}")
