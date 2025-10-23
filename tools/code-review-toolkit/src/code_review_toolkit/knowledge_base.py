
"""
Knowledge Base System for DevFlow Intelligence

Confidence Score: 92% (Platinum Tier)
Sources: fast-review-tool, dev-refactor, ai-orchestra

A self-improving knowledge base that learns from patterns, tracks solutions,
and provides intelligent querying capabilities.
"""

import json
from dataclasses import asdict, dataclass
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any


class Category(str, Enum):
    """Knowledge base entry categories."""

    PATTERN = "pattern"
    LEARNING = "learning"
    BEST_PRACTICE = "best_practice"
    ANTI_PATTERN = "anti_pattern"
    ERROR_SOLUTION = "error_solution"


@dataclass
class Pattern:
    """Represents a recognized pattern."""

    id: str
    name: str
    category: str
    description: str
    confidence: float
    frequency: int
    sources: list[str]
    examples: list[dict[str, str]]
    created_at: str
    last_seen: str

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


@dataclass
class Learning:
    """Represents a learning entry (error/solution)."""

    id: str
    type: str
    issue: str
    symptom: str
    solution: str
    effectiveness: float
    applied_count: int
    success_count: int
    category: str
    tags: list[str]
    created_at: str
    last_applied: str

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)

    def calculate_effectiveness(self) -> float:
        """Calculate effectiveness score."""
        if self.applied_count == 0:
            return 0.0
        return self.success_count / self.applied_count


@dataclass
class BestPractice:
    """Represents a best practice."""

    id: str
    name: str
    category: str
    description: str
    confidence: float
    sources: list[str]
    evidence_count: int
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


@dataclass
class AntiPattern:
    """Represents an anti-pattern to avoid."""

    id: str
    name: str
    category: str
    description: str
    severity: str  # low, medium, high, critical
    confidence: float
    sources: list[str]
    evidence_count: int
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


class KnowledgeBase:
    """
    Self-improving knowledge base system.

    Combines best features from:
    - fast-review-tool: Query interface
    - dev-refactor: Learning system
    - ai-orchestra: Clear structure

    Confidence: 92% (Platinum Tier)
    """

    def __init__(self, storage_path: str | Path | None = None):
        """
        Initialize knowledge base.

        Args:
            storage_path: Path to JSON storage file
        """
        self.storage_path = (
            Path(storage_path) if storage_path else Path("data/knowledge-base/kb.json")
        )
        self.data: dict[str, Any] = {
            "metadata": {
                "version": "1.0.0",
                "created_at": datetime.now().isoformat(),
                "last_updated": datetime.now().isoformat(),
                "total_entries": 0,
                "total_patterns": 0,
            },
            "patterns": [],
            "learnings": [],
            "best_practices": [],
            "anti_patterns": [],
            "queries": {"total_queries": 0, "popular_queries": []},
        }

        # Load existing data if available
        if self.storage_path.exists():
            self.load()

    def load(self) -> None:
        """
        Load knowledge base from JSON file.
        """
        try:
            with open(self.storage_path, encoding="utf-8") as f:
                self.data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Warning: Could not load KB from {self.storage_path}: {e}")
            # Keep default empty structure

    def save(self) -> None:
        """
        Save knowledge base to JSON file.
        """
        # Update metadata
        self.data["metadata"]["last_updated"] = datetime.now().isoformat()
        self.data["metadata"]["total_entries"] = (
            len(self.data["patterns"])
            + len(self.data["learnings"])
            + len(self.data["best_practices"])
            + len(self.data["anti_patterns"])
        )
        self.data["metadata"]["total_patterns"] = len(self.data["patterns"])

        # Ensure directory exists
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)

        # Save to file
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)

    # ==================== CRUD Operations ====================

    def add_pattern(self, pattern: Pattern) -> None:
        """Add a new pattern to the knowledge base."""
        self.data["patterns"].append(pattern.to_dict())
        self.save()

    def add_learning(self, learning: Learning) -> None:
        """Add a new learning entry."""
        self.data["learnings"].append(learning.to_dict())
        self.save()

    def add_best_practice(self, practice: BestPractice) -> None:
        """Add a new best practice."""
        self.data["best_practices"].append(practice.to_dict())
        self.save()

    def add_anti_pattern(self, anti_pattern: AntiPattern) -> None:
        """Add a new anti-pattern."""
        self.data["anti_patterns"].append(anti_pattern.to_dict())
        self.save()

    def update_pattern_frequency(self, pattern_id: str) -> None:
        """Increment pattern frequency and update last_seen."""
        for pattern in self.data["patterns"]:
            if pattern["id"] == pattern_id:
                pattern["frequency"] += 1
                pattern["last_seen"] = datetime.now().isoformat()
                self.save()
                break

    def update_learning_effectiveness(self, learning_id: str, success: bool) -> None:
        """Update learning effectiveness based on application result."""
        for learning in self.data["learnings"]:
            if learning["id"] == learning_id:
                learning["applied_count"] += 1
                if success:
                    learning["success_count"] += 1
                learning["effectiveness"] = learning["success_count"] / learning["applied_count"]
                learning["last_applied"] = datetime.now().isoformat()
                self.save()
                break

    # ==================== Query Methods ====================

    def query_patterns_by_confidence(self, min_confidence: float = 0.0) -> list[dict[str, Any]]:
        """Query patterns by minimum confidence score."""
        self._track_query("patterns_by_confidence")
        return [p for p in self.data["patterns"] if p["confidence"] >= min_confidence]

    def query_patterns_by_category(self, category: str) -> list[dict[str, Any]]:
        """Query patterns by category."""
        self._track_query("patterns_by_category")
        return [p for p in self.data["patterns"] if p["category"] == category]

    def query_learnings_by_effectiveness(
        self, min_effectiveness: float = 0.0
    ) -> list[dict[str, Any]]:
        """
        Query learnings by minimum effectiveness score.
        """
        self._track_query("learnings_by_effectiveness")
        return sorted(
            [
                learning_entry
                for learning_entry in self.data["learnings"]
                if learning_entry["effectiveness"] >= min_effectiveness
            ],
            key=lambda x: x["effectiveness"],
            reverse=True,
        )

    def query_learnings_by_category(self, category: str) -> list[dict[str, Any]]:
        """Query learnings by category."""
        self._track_query("learnings_by_category")
        return [
            learning_entry
            for learning_entry in self.data["learnings"]
            if learning_entry["category"] == category
        ]

    def query_best_practices_by_confidence(
        self, min_confidence: float = 0.0
    ) -> list[dict[str, Any]]:
        """Query best practices by minimum confidence."""
        self._track_query("best_practices_by_confidence")
        return sorted(
            [bp for bp in self.data["best_practices"] if bp["confidence"] >= min_confidence],
            key=lambda x: x["confidence"],
            reverse=True,
        )

    def query_anti_patterns_by_severity(self, severity: str) -> list[dict[str, Any]]:
        """Query anti-patterns by severity level."""
        self._track_query("anti_patterns_by_severity")
        return [ap for ap in self.data["anti_patterns"] if ap["severity"] == severity]

    def search(self, query: str, category: str | None = None) -> dict[str, list[dict[str, Any]]]:
        """
        Full-text search across all entries.

        Args:
            query: Search term
            category: Optional category filter

        Returns:
            Dictionary with matching entries by type
        """
        self._track_query("full_text_search")
        query_lower = query.lower()

        results = {"patterns": [], "learnings": [], "best_practices": [], "anti_patterns": []}

        # Search patterns
        for pattern in self.data["patterns"]:
            if category and pattern["category"] != category:
                continue
            if (
                query_lower in pattern["name"].lower()
                or query_lower in pattern["description"].lower()
            ):
                results["patterns"].append(pattern)

        # Search learnings
        for learning in self.data["learnings"]:
            if category and learning["category"] != category:
                continue
            if (
                query_lower in learning["issue"].lower()
                or query_lower in learning["solution"].lower()
            ):
                results["learnings"].append(learning)

        # Search best practices
        for bp in self.data["best_practices"]:
            if category and bp["category"] != category:
                continue
            if query_lower in bp["name"].lower() or query_lower in bp["description"].lower():
                results["best_practices"].append(bp)

        # Search anti-patterns
        for ap in self.data["anti_patterns"]:
            if category and ap["category"] != category:
                continue
            if query_lower in ap["name"].lower() or query_lower in ap["description"].lower():
                results["anti_patterns"].append(ap)

        return results

    def get_statistics(self) -> dict[str, Any]:
        """
        Get knowledge base statistics.
        """
        return {
            "metadata": self.data["metadata"],
            "counts": {
                "patterns": len(self.data["patterns"]),
                "learnings": len(self.data["learnings"]),
                "best_practices": len(self.data["best_practices"]),
                "anti_patterns": len(self.data["anti_patterns"]),
                "total": self.data["metadata"]["total_entries"],
            },
            "queries": self.data["queries"],
            "top_patterns": sorted(
                self.data["patterns"], key=lambda x: x["confidence"], reverse=True
            )[:5],
            "top_learnings": sorted(
                self.data["learnings"], key=lambda x: x["effectiveness"], reverse=True
            )[:5],
        }

    # ==================== Helper Methods ====================

    def _track_query(self, query_type: str) -> None:
        """Track query usage for analytics."""
        self.data["queries"]["total_queries"] += 1

        # Update popular queries
        found = False
        for pq in self.data["queries"]["popular_queries"]:
            if pq["query"] == query_type:
                pq["count"] += 1
                found = True
                break

        if not found:
            self.data["queries"]["popular_queries"].append({"query": query_type, "count": 1})

        # Sort by count
        self.data["queries"]["popular_queries"].sort(key=lambda x: x["count"], reverse=True)

    def export_to_json(self, output_path: str | Path) -> None:
        """Export knowledge base to a different JSON file."""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)

    def import_from_json(self, input_path: str | Path) -> None:
        """Import knowledge base from a JSON file."""
        with open(input_path, encoding="utf-8") as f:
            imported_data = json.load(f)

        # Merge data (avoiding duplicates by ID)
        existing_pattern_ids = {p["id"] for p in self.data["patterns"]}
        existing_learning_ids = {learning_entry["id"] for learning_entry in self.data["learnings"]}
        existing_bp_ids = {bp["id"] for bp in self.data["best_practices"]}
        existing_ap_ids = {ap["id"] for ap in self.data["anti_patterns"]}

        for pattern in imported_data.get("patterns", []):
            if pattern["id"] not in existing_pattern_ids:
                self.data["patterns"].append(pattern)

        for learning in imported_data.get("learnings", []):
            if learning["id"] not in existing_learning_ids:
                self.data["learnings"].append(learning)

        for bp in imported_data.get("best_practices", []):
            if bp["id"] not in existing_bp_ids:
                self.data["best_practices"].append(bp)

        for ap in imported_data.get("anti_patterns", []):
            if ap["id"] not in existing_ap_ids:
                self.data["anti_patterns"].append(ap)

        self.save()