"""
Populate Knowledge Base with Consolidated Patterns

This script adds the newly consolidated patterns to the KB,
creating a self-accelerating feedback loop.
"""

import sys
from pathlib import Path
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.intelligence.knowledge_base import (
    KnowledgeBase,
    Pattern,
    BestPractice
)


def main():
    """Populate KB with consolidated patterns."""
    print("=" * 60)
    print("Populating Knowledge Base with Consolidated Patterns")
    print("=" * 60)
    print()
    
    # Initialize KB
    kb = KnowledgeBase(storage_path="data/knowledge-base/kb.json")
    print("✅ Knowledge Base loaded")
    print()
    
    # Pattern 1: Pre-flight Check Pattern
    print("1. Adding Pre-flight Check Pattern...")
    preflight_pattern = Pattern(
        id="pattern_preflight_001",
        name="Pre-flight Check Pattern",
        category="safety",
        description="Analyze before executing risky operations. Pattern: Analyze → Report → Confirm → Execute",
        confidence=0.93,
        frequency=1,
        sources=["dev-refactor (gadd)", "unified-devflow"],
        examples=[
            {
                "file": "lib/validators/preflight.py",
                "implementation": "PreflightChecker class with validators"
            },
            {
                "original": "dev-refactor/scripts/gadd",
                "usage": "Git add with pre-flight analysis"
            }
        ],
        created_at=datetime.now().isoformat(),
        last_seen=datetime.now().isoformat()
    )
    kb.add_pattern(preflight_pattern)
    print(f"   ✅ Added: {preflight_pattern.name} (confidence: {preflight_pattern.confidence})")
    print(f"   📦 Consolidated to: lib/validators/preflight.py")
    print()
    
    # Pattern 2: Query Interface Pattern
    print("2. Adding Query Interface Pattern...")
    query_pattern = Pattern(
        id="pattern_query_001",
        name="Query Interface Pattern",
        category="data_access",
        description="Flexible querying with multiple filter types. Provides query_by_field, query_by_range, search, etc.",
        confidence=0.90,
        frequency=1,
        sources=["fast-review-tool (knowledge_query.py)"],
        examples=[
            {
                "file": "lib/utils/queryable.py",
                "implementation": "Queryable mixin class"
            },
            {
                "original": "fast-review-tool/knowledge_query.py",
                "usage": "Query knowledge base by various criteria"
            }
        ],
        created_at=datetime.now().isoformat(),
        last_seen=datetime.now().isoformat()
    )
    kb.add_pattern(query_pattern)
    print(f"   ✅ Added: {query_pattern.name} (confidence: {query_pattern.confidence})")
    print(f"   📦 Consolidated to: lib/utils/queryable.py")
    print()
    
    # Pattern 3: Learning System Pattern
    print("3. Adding Learning System Pattern...")
    learning_pattern = Pattern(
        id="pattern_learning_001",
        name="Learning System Pattern",
        category="intelligence",
        description="Self-improving system that learns from observations. Pattern: Observe → Learn → Predict → Improve",
        confidence=0.90,
        frequency=1,
        sources=["dev-refactor (error learning, effectiveness tracking)"],
        examples=[
            {
                "file": "lib/learning/learner.py",
                "implementation": "Learner base class with observation and prediction"
            },
            {
                "original": "dev-refactor/knowledge_base/",
                "usage": "Error learning and solution effectiveness tracking"
            }
        ],
        created_at=datetime.now().isoformat(),
        last_seen=datetime.now().isoformat()
    )
    kb.add_pattern(learning_pattern)
    print(f"   ✅ Added: {learning_pattern.name} (confidence: {learning_pattern.confidence})")
    print(f"   📦 Consolidated to: lib/learning/learner.py")
    print()
    
    # Best Practice 1: Reusable Pattern Libraries
    print("4. Adding Best Practice: Reusable Pattern Libraries...")
    reusable_bp = BestPractice(
        id="bp_reusable_001",
        name="Create Reusable Pattern Libraries",
        category="code_organization",
        description="Extract common patterns into reusable libraries (lib/) for use across all components",
        confidence=0.95,
        sources=["self-accelerating extraction strategy"],
        evidence_count=3,
        created_at=datetime.now().isoformat()
    )
    kb.add_best_practice(reusable_bp)
    print(f"   ✅ Added: {reusable_bp.name} (confidence: {reusable_bp.confidence})")
    print()
    
    # Best Practice 2: Self-Accelerating Extraction
    print("5. Adding Best Practice: Self-Accelerating Extraction...")
    self_accel_bp = BestPractice(
        id="bp_self_accel_001",
        name="Self-Accelerating Extraction",
        category="methodology",
        description="Use extracted patterns immediately to accelerate further extraction. Creates exponential improvement.",
        confidence=0.92,
        sources=["progressive build methodology"],
        evidence_count=1,
        created_at=datetime.now().isoformat()
    )
    kb.add_best_practice(self_accel_bp)
    print(f"   ✅ Added: {self_accel_bp.name} (confidence: {self_accel_bp.confidence})")
    print()
    
    # Get statistics
    print("6. Knowledge Base Statistics...")
    stats = kb.get_statistics()
    print(f"   Total entries: {stats['counts']['total']}")
    print(f"   Patterns: {stats['counts']['patterns']}")
    print(f"   Best Practices: {stats['counts']['best_practices']}")
    print()
    
    # Show top patterns
    print("7. Top Patterns by Confidence:")
    for i, pattern in enumerate(stats['top_patterns'][:5], 1):
        print(f"   {i}. {pattern['name']} - {pattern['confidence']:.0%}")
    print()
    
    print("=" * 60)
    print("✅ Knowledge Base populated successfully!")
    print(f"📊 Total patterns: {stats['counts']['patterns']}")
    print(f"📊 Total best practices: {stats['counts']['best_practices']}")
    print(f"💾 Saved to: {kb.storage_path}")
    print("=" * 60)
    print()
    print("🚀 These patterns can now be reused in all future steps!")
    print("   - Step 3: Use Learner for pattern recognition")
    print("   - Step 4: Use PreflightChecker for git operations")
    print("   - All steps: Use Queryable for data access")


if __name__ == "__main__":
    main()
