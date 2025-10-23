"""
Integrates with devflow-intelligence to learn from code review findings.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

from .knowledge_base import KnowledgeBase, Learning, Pattern


class PatternLearner:
    """
    A class to learn from code review findings and feed them to the KnowledgeBase.
    """

    def __init__(self, kb_dir: Path | None = None):
        self.kb = KnowledgeBase(storage_path=kb_dir / "kb.json" if kb_dir else None)

    def learn_from_findings(self, findings: List[Dict[str, Any]], target_path: Path):
        """
        Learns from a list of code review findings.

        Args:
            findings: A list of findings, where each finding is a dictionary.
            target_path: The root path of the reviewed code.
        """
        if not findings:
            return

        for finding in findings:
            learning_entry = Learning(
                id=f"review_finding_{datetime.now().timestamp()}_{hash(str(finding))}",
                type="review_finding",
                issue=finding.get("issue", "Unknown issue"),
                symptom=(
                    f"File: {finding.get('file', 'unknown')}, "
                    f"Category: {finding.get('category', 'unknown')}"
                ),
                solution=finding.get("suggestion", "Investigate and resolve."),
                effectiveness=0.0,  # Initial effectiveness
                applied_count=1,
                success_count=0,
                category=finding.get("category", "general"),
                tags=["code-review", finding.get("category", "general")],
                created_at=datetime.now().isoformat(),
                last_applied=datetime.now().isoformat(),
            )
            self.kb.add_learning(learning_entry)

        print(f"Successfully learned from {len(findings)} code review findings.")
        self.identify_and_store_patterns()

    def identify_and_store_patterns(self, frequency_threshold: int = 2) -> None:
        """
        Identifies and stores higher-level patterns and anti-patterns
        from existing Learning entries in the KnowledgeBase based on frequency.
        """
        print(
            "Identifying and storing higher-level patterns and anti-patterns based on frequency..."
        )

        all_learnings = self.kb.data["learnings"]

        # Count occurrences of each issue category
        issue_category_counts = {}
        for learning in all_learnings:
            category = learning.get("category", "unknown")
            issue = learning.get("issue", "unknown")
            key = f"{category}::{issue}"
            issue_category_counts[key] = issue_category_counts.get(key, 0) + 1

        # Identify patterns based on frequency threshold
        for key, count in issue_category_counts.items():
            if count >= frequency_threshold:
                category, issue = key.split("::")
                pattern_id = f"kb_pattern_{hash(key)}"

                # Check if pattern already exists to avoid duplicates
                if not any(p["id"] == pattern_id for p in self.kb.data["patterns"]):
                    pattern_entry = Pattern(
                        id=pattern_id,
                        name=f"Frequent Issue: {issue}",
                        category=category,
                        description=(
                            f"This issue ({issue}) occurs frequently ({count} times) "
                            f"in category {category}."
                        ),
                        confidence=min(1.0, count / 5.0),  # Simple confidence based on frequency
                        frequency=count,
                        sources=["pattern_learner"],
                        examples=[],  # Can be populated with actual examples later
                        created_at=datetime.now().isoformat(),
                        last_seen=datetime.now().isoformat(),
                    )
                    self.kb.add_pattern(pattern_entry)
                    print(f"  ✅ Identified and stored new pattern: {pattern_entry.name}")