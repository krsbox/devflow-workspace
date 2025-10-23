"""
Task Manager - Task Scheduling and Management

Confidence: 80%
Manages tasks with scheduling and priorities.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class Priority(Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


@dataclass
class Task:
    """A managed task."""

    id: str
    name: str
    priority: Priority = Priority.MEDIUM
    status: str = "pending"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())


class TaskManager:
    """Task scheduling and management."""

    def __init__(self):
        self.tasks: list[Task] = []
        self.stats = {"created": 0, "completed": 0}

    def create_task(self, task_id: str, name: str, priority: Priority = Priority.MEDIUM) -> Task:
        """Create a new task."""
        task = Task(id=task_id, name=name, priority=priority)
        self.tasks.append(task)
        self.stats["created"] += 1
        return task

    def complete_task(self, task_id: str) -> bool:
        """Mark task as complete."""
        for task in self.tasks:
            if task.id == task_id:
                task.status = "completed"
                self.stats["completed"] += 1
                return True
        return False

    def get_pending_tasks(self) -> list[Task]:
        """Get pending tasks sorted by priority."""
        pending = [t for t in self.tasks if t.status == "pending"]
        return sorted(pending, key=lambda t: ["high", "medium", "low"].index(t.priority.value))


if __name__ == "__main__":
    manager = TaskManager()
    task = manager.create_task("t1", "Test Task", Priority.HIGH)
    print(f"Created: {task.name}")
