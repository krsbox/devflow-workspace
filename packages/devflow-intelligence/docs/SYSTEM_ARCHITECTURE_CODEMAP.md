# DevFlow Intelligence - System Architecture Codemap

**Generated**: October 17, 2025  
**Codemap ID**: ad132b3d-b5ff-4731-a62c-02993c8c9ab3  
**Purpose**: Visual guide to key data flows and control paths

---

## Overview

This codemap traces 5 core architectural flows through DevFlow Intelligence:

1. **Safety Check Execution** - Dual-engine validation (Confidence: 91%)
2. **Learning Observation Cycle** - Self-improving patterns (Confidence: 90%)
3. **Smart Git Add** - Pre-flight validated operations (Confidence: 92%)
4. **Workflow Execution** - Task orchestration (Confidence: 89%)
5. **Knowledge Base Queries** - Intelligent retrieval (Confidence: 92%)

---

## Flow 1: Safety Check Execution

### Architecture

```
SafetyChecker.__init__() [1a]
├── CustomRuleEngine [1b] → Loads safety_rules.json
└── PreflightChecker [1c] → Adds validators

SafetyChecker.check() [1d]
├── _run_custom_rules() [1e] → Regex patterns
├── _run_preflight_checks() [1f] → Python validators
└── _aggregate_results() [1g] → Unified SafetyCheckResult
```

### Key Files
- `src/core/safety_checks.py` (460 lines, 90% confidence)
- `lib/validators/preflight.py` (317 lines, 93% confidence)
- `config/safety_rules.json` (10 rules)

---

## Flow 2: Learning Observation Cycle

### Architecture

```
Learner.__init__() [2a]
└── Initialize storage, patterns, observations

Learner.observe() [2b]
├── Create Observation [2c]
├── Update success_rate
├── _learn_from_observation() [2d]
│   └── Calculate effectiveness = success_count / count
└── Auto-save

Learner.predict() [2e]
├── _find_similar_observations() [2f]
├── Calculate confidence [2g]
└── Return Prediction

Learner.get_insights() [2h]
├── Recent performance
├── Common failures
└── Best practices
```

### Key Files
- `lib/learning/learner.py` (450 lines, 90% confidence)

---

## Flow 3: Smart Git Add Integration

### Architecture

```
SmartGitAdd.__init__() [3a]
├── PreflightChecker [3b] → Setup validators
└── Learner [3c] → Track operations

SmartGitAdd.add() [3d]
├── preflight.check() [3e] → Validate files
├── preflight.confirm() [3f] → User approval
├── Execute git add [3g]
│   ├── _execute_gadd() (if available)
│   └── _execute_git_add() (fallback)
└── _learn_from_operation() [3h]
```

### Key Files
- `src/integrations/git/smart_add.py` (402 lines, 92% confidence)

---

## Flow 4: Workflow Task Execution

### Architecture

```
WorkflowEngine.__init__() [4a]
└── Initialize task registry, context, handlers

WorkflowEngine.execute_workflow() [4b]
├── Parse workflow [4c]
│   ├── Extract tasks
│   ├── Build dependency graph
│   └── Validate
└── Execute tasks [4d]
    ├── Check dependencies
    ├── Execute with error handling
    └── Parallel execution where possible
```

### Key Files
- `src/automation/workflow_engine.py` (89% confidence)

---

## Flow 5: Knowledge Base Queries

### Architecture

```
KnowledgeBase.__init__() [5a]
└── Load patterns, learnings, best_practices, anti_patterns

query_patterns_by_confidence() [5b]
└── _track_query() [5c] → Analytics

query_learnings_by_effectiveness() [5d]
└── Sort by effectiveness

search() [5e]
└── Full-text across all types

update_pattern_frequency() [5f]
└── Increment frequency, update last_seen

update_learning_effectiveness() [5g]
└── effectiveness = success_count / applied_count [5h]
```

### Key Files
- `src/intelligence/knowledge_base.py` (416 lines, 92% confidence)

---

## Integration Points

### Toolkit Integration
- CustomRuleEngine from `code-review-toolkit`
- Regex-based pattern matching

### Safe Subprocess
- All git operations use `safe_subprocess`
- Timeout protection (30-120 seconds)

### Learning Integration
- SmartGitAdd → Learner
- All operations tracked for improvement

---

## Performance Characteristics

| Operation | Time | Scalability |
|-----------|------|-------------|
| Safety check (1 file) | <100ms | Linear |
| Safety check (100 files) | <5s | Linear |
| KB query | <50ms | Constant |
| Learning prediction | <100ms | Linear |
| Git operation | 1-5s | Linear |

---

## Documentation References

- **Complete Details**: See `COMPREHENSIVE_SYSTEM_DOCUMENTATION.md`
- **Implementation**: See `TECHNICAL_DEEP_DIVE.md`
- **Analysis**: See `ANALYSIS_FINDINGS_SUMMARY.md`

---

**Codemap Status**: ✅ Complete  
**Last Updated**: October 17, 2025
