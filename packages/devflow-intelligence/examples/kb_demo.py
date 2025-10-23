"""
Knowledge Base Demo

Demonstrates the usage of the DevFlow Intelligence Knowledge Base system.
"""

import sys
from pathlib import Path
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.intelligence.knowledge_base import (
    KnowledgeBase,
    Pattern,
    Learning,
    BestPractice,
    AntiPattern
)


def main():
    """Demonstrate KB functionality."""
    print("=" * 60)
    print("DevFlow Intelligence - Knowledge Base Demo")
    print("=" * 60)
    print()
    
    # Initialize KB
    print("1. Initializing Knowledge Base...")
    kb = KnowledgeBase(storage_path="data/knowledge-base/demo_kb.json")
    print("✅ Knowledge Base initialized")
    print()
    
    # Add a pattern
    print("2. Adding a pattern...")
    pattern = Pattern(
        id="pattern_001",
        name="Pre-flight check pattern",
        category="safety",
        description="Analyze before executing risky operations",
        confidence=0.93,
        frequency=1,
        sources=["dev-refactor", "unified-devflow"],
        examples=[{"file": "gadd", "implementation": "analyze_unstaged_files()"}],
        created_at=datetime.now().isoformat(),
        last_seen=datetime.now().isoformat()
    )
    kb.add_pattern(pattern)
    print(f"✅ Added pattern: {pattern.name} (confidence: {pattern.confidence})")
    print()
    
    # Add a learning
    print("3. Adding a learning entry...")
    learning = Learning(
        id="learning_001",
        type="error_solution",
        issue="Permission denied on script execution",
        symptom="bash: ./script.sh: Permission denied",
        solution="chmod +x script.sh",
        effectiveness=0.98,
        applied_count=25,
        success_count=24,
        category="permissions",
        tags=["bash", "permissions", "common"],
        created_at=datetime.now().isoformat(),
        last_applied=datetime.now().isoformat()
    )
    kb.add_learning(learning)
    print(f"✅ Added learning: {learning.issue}")
    print(f"   Solution: {learning.solution}")
    print(f"   Effectiveness: {learning.effectiveness}")
    print()
    
    # Add a best practice
    print("4. Adding a best practice...")
    best_practice = BestPractice(
        id="bp_001",
        name="Use src/ directory",
        category="project_structure",
        description="Separate source code from other files",
        confidence=0.90,
        sources=["dev-refactor", "unified-devflow", "fast-review-tool"],
        evidence_count=3,
        created_at=datetime.now().isoformat()
    )
    kb.add_best_practice(best_practice)
    print(f"✅ Added best practice: {best_practice.name}")
    print(f"   Confidence: {best_practice.confidence}")
    print(f"   Sources: {', '.join(best_practice.sources)}")
    print()
    
    # Add an anti-pattern
    print("5. Adding an anti-pattern...")
    anti_pattern = AntiPattern(
        id="ap_001",
        name="Root directory clutter",
        category="project_structure",
        description="Too many files in project root",
        severity="high",
        confidence=0.95,
        sources=["ai-orchestra"],
        evidence_count=1,
        created_at=datetime.now().isoformat()
    )
    kb.add_anti_pattern(anti_pattern)
    print(f"✅ Added anti-pattern: {anti_pattern.name}")
    print(f"   Severity: {anti_pattern.severity}")
    print(f"   Confidence: {anti_pattern.confidence}")
    print()
    
    # Query patterns
    print("6. Querying patterns by confidence (>= 0.90)...")
    patterns = kb.query_patterns_by_confidence(min_confidence=0.90)
    print(f"✅ Found {len(patterns)} pattern(s):")
    for p in patterns:
        print(f"   - {p['name']} (confidence: {p['confidence']})")
    print()
    
    # Query learnings
    print("7. Querying learnings by effectiveness (>= 0.95)...")
    learnings = kb.query_learnings_by_effectiveness(min_effectiveness=0.95)
    print(f"✅ Found {len(learnings)} learning(s):")
    for l in learnings:
        print(f"   - {l['issue']}")
        print(f"     Effectiveness: {l['effectiveness']}")
    print()
    
    # Search
    print("8. Searching for 'permission'...")
    results = kb.search("permission")
    total = sum(len(v) for v in results.values())
    print(f"✅ Found {total} result(s):")
    for category, items in results.items():
        if items:
            print(f"   {category}: {len(items)}")
    print()
    
    # Get statistics
    print("9. Getting statistics...")
    stats = kb.get_statistics()
    print("✅ Knowledge Base Statistics:")
    print(f"   Total entries: {stats['counts']['total']}")
    print(f"   Patterns: {stats['counts']['patterns']}")
    print(f"   Learnings: {stats['counts']['learnings']}")
    print(f"   Best Practices: {stats['counts']['best_practices']}")
    print(f"   Anti-Patterns: {stats['counts']['anti_patterns']}")
    print(f"   Total queries: {stats['queries']['total_queries']}")
    print()
    
    # Update pattern frequency
    print("10. Updating pattern frequency...")
    kb.update_pattern_frequency("pattern_001")
    updated_pattern = kb.data["patterns"][0]
    print(f"✅ Pattern frequency updated: {updated_pattern['frequency']}")
    print()
    
    # Update learning effectiveness
    print("11. Updating learning effectiveness (success)...")
    kb.update_learning_effectiveness("learning_001", success=True)
    updated_learning = kb.data["learnings"][0]
    print(f"✅ Learning effectiveness updated: {updated_learning['effectiveness']:.4f}")
    print(f"   Applied: {updated_learning['applied_count']}, Success: {updated_learning['success_count']}")
    print()
    
    print("=" * 60)
    print("Demo Complete!")
    print(f"Knowledge Base saved to: {kb.storage_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()
