# Quick Start Guide

Get up and running with DevFlow Intelligence in 5 minutes.

---

## Prerequisites

Before you begin, ensure you have:

- Python 3.8 or higher
- Git installed
- Basic command-line knowledge
- A code editor (VS Code, PyCharm, etc.)

---

## Installation

### 1. Install via pip

```bash
pip install devflow-intelligence
```

### 2. Verify Installation

```bash
devflow --version
# Output: DevFlow Intelligence v1.0.0
```

---

## Your First Safety Check

### 1. Create a Test File

Create a file called `test.py`:

```python
# test.py
password = "hardcoded_secret_123"  # This will be detected!

def hello():
    print("Hello, DevFlow!")

hello()
```

### 2. Run Safety Check

```bash
devflow check test.py
```

### 3. Review Results

```
🔍 Safety Check Results
═══════════════════════════════════════

❌ CRITICAL: Hardcoded password detected
   File: test.py:2
   Suggestion: Use environment variables

Summary:
  Total issues: 1
  Critical: 1
  Errors: 0
  Warnings: 0

🔴 Cannot proceed - critical issue(s) found
```

### 4. Fix the Issue

Update `test.py`:

```python
# test.py
import os

password = os.getenv("PASSWORD")  # ✅ Much better!

def hello():
    print("Hello, DevFlow!")

hello()
```

### 5. Check Again

```bash
devflow check test.py
```

```
✅ All checks passed - no issues detected
```

---

## Using Smart Git Add

### 1. Stage Files with Validation

Instead of `git add`, use:

```bash
devflow git add test.py
```

### 2. Pre-flight Analysis

DevFlow will:
- ✅ Check for secrets
- ✅ Detect TODOs
- ✅ Validate file exists
- ✅ Check permissions

### 3. Interactive Confirmation

```
🔍 Pre-flight Check Results
═══════════════════════════════════════

✅ All checks passed

Files to stage:
  - test.py

Proceed with git add? (y/N): y

✅ Files staged successfully!
```

---

## Creating Your First Workflow

### 1. Create Workflow File

Create `workflow.yml`:

```yaml
name: Code Quality Check
steps:
  - name: Safety Check
    action: safety_check
    targets:
      - "src/**/*.py"
  
  - name: Run Tests
    action: run_command
    command: pytest
  
  - name: Git Add
    action: git_add
    files:
      - "src/"
```

### 2. Run Workflow

```bash
devflow workflow run workflow.yml
```

### 3. View Results

```
🚀 Workflow: Code Quality Check
═══════════════════════════════════════

✅ Step 1: Safety Check (passed)
✅ Step 2: Run Tests (passed)
✅ Step 3: Git Add (completed)

Workflow completed successfully!
```

---

## Using the Knowledge Base

### 1. Query Patterns

```python
from devflow_intelligence import KnowledgeBase

kb = KnowledgeBase()

# Find high-confidence patterns
patterns = kb.query_patterns_by_confidence(0.90)

for pattern in patterns:
    print(f"{pattern['name']}: {pattern['confidence']:.0%}")
```

### 2. Add Learning

```python
from devflow_intelligence import Learning

learning = Learning(
    id="learn_001",
    type="error_solution",
    issue="Import error: module not found",
    symptom="ModuleNotFoundError: No module named 'requests'",
    solution="pip install requests",
    effectiveness=0.95,
    applied_count=10,
    success_count=9,
    category="dependencies",
    tags=["python", "pip", "dependencies"]
)

kb.add_learning(learning)
```

### 3. Search Knowledge Base

```python
# Full-text search
results = kb.search("git merge")

print(f"Found {len(results['patterns'])} patterns")
print(f"Found {len(results['learnings'])} learnings")
```

---

## Configuration

### 1. Create Config File

Create `.devflow/config.yml`:

```yaml
# Safety checks configuration
safety:
  enable_custom_rules: true
  enable_preflight: true
  strict_mode: false

# Learning configuration
learning:
  enable: true
  auto_save: true
  storage_path: "data/learning/"

# Git integration
git:
  enable_smart_add: true
  enable_safe_merge: true
  use_gadd: true
```

### 2. Load Configuration

```python
from devflow_intelligence import Config

config = Config.load(".devflow/config.yml")
```

---

## Next Steps

Now that you've completed the quick start, explore:

### Learn Core Concepts
- [Progressive Build Methodology](../core-concepts/progressive-build.md)
- [Confidence Scoring](../core-concepts/confidence-scoring.md)
- [Safety Checks](../core-concepts/safety-checks.md)

### Explore Components
- [Safety Checker](../components/safety-checker.md)
- [Knowledge Base](../components/knowledge-base.md)
- [Smart Git Add](../components/smart-git-add.md)

### Follow Tutorials
- [Building Custom Validator](../tutorials/building-custom-validator.md)
- [Creating Workflow](../tutorials/creating-workflow.md)
- [Implementing Learning](../tutorials/implementing-learning.md)

---

## Common Commands

```bash
# Check files
devflow check <files>

# Smart git add
devflow git add <files>

# Run workflow
devflow workflow run <workflow.yml>

# Query knowledge base
devflow kb search <query>

# Show statistics
devflow stats

# Get help
devflow --help
```

---

## Troubleshooting

### Command not found

```bash
# Ensure DevFlow is in PATH
which devflow

# If not, add to PATH
export PATH="$PATH:~/.local/bin"
```

### Import errors

```python
# Verify installation
pip show devflow-intelligence

# Reinstall if needed
pip install --upgrade devflow-intelligence
```

### Configuration issues

```bash
# Validate configuration
devflow config validate

# Show current config
devflow config show
```

---

## Getting Help

- **[FAQ](../troubleshooting/faq.md)** - Common questions
- **[Common Issues](../troubleshooting/common-issues.md)** - Known problems
- **[GitHub Discussions](https://github.com/devflow/devflow-intelligence/discussions)** - Ask questions
- **[API Reference](../api-reference/index.md)** - Detailed documentation

---

**Next**: [Configuration Guide](configuration.md) →
