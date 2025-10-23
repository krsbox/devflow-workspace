# Shared Tools - Consolidated Working Code

**Purpose**: Real, working tools extracted directly from proven projects  
**Approach**: Direct extraction, not recreation  
**Confidence**: 85%+ (battle-tested code)

---

## 📁 Directory Structure

```
shared-tools/
├── git/               # Git intelligence tools
├── analysis/          # Code analysis tools
├── automation/        # Automation scripts
└── utils/             # Utility functions
```

---

## 🔧 Git Intelligence Tools (Tier 1)

### gadd - Intelligent Git Add
**Source**: dev-refactor/scripts/gadd  
**Confidence**: 93%  
**Lines**: 163

**Features**:
- Pre-flight analysis of unstaged files
- Detects common issues (secrets, unquoted variables, merge conflicts)
- Interactive confirmation
- Learning integration

**Usage**:
```bash
./shared-tools/git/gadd [files...]
./shared-tools/git/gadd              # Add all changes
./shared-tools/git/gadd --help
```

**Extracted Logic**:
- ✅ `analyze_unstaged_files()` - Scans files before adding
- ✅ `analyze_file_quick()` - Quick pattern matching
- ✅ `perform_intelligent_add()` - Main add logic
- ✅ Shell script checks (unquoted vars, secrets)
- ✅ Python/SQL checks (hardcoded connections)
- ✅ Config file checks (merge conflicts)

---

## 📊 Extraction Status

### Completed (1 tool)
- ✅ gadd (git intelligence)

### In Progress (Priority Queue)
1. **health_check.sh** - System health monitoring
2. **error_learner.py** - Error learning system
3. **predictive_engine.py** - Predictive analysis
4. **kb_wrapper.sh** - Knowledge base wrapper
5. **universal_wrapper.sh** - Universal command wrapper

### Planned (High Value)
- Git tools: gcommit, gsafe, git_intelligence_installer.sh
- Analysis: code_analysis.sh, code_review_unified.py
- Automation: workflow_learning_integration.sh
- Learning: learning_acceleration.py, learning_dashboard.py
- Monitoring: monitoring_dashboard.py, predictive_dashboard.py

---

## 🎯 Consolidation Principles

### 1. Direct Extraction
- Copy actual working code
- Preserve original logic
- Minimal modifications
- Keep comments and documentation

### 2. Source Documentation
Each tool includes:
- Original source project
- Original file path
- Confidence score
- Extraction date
- Known dependencies

### 3. Compatibility
- Works standalone
- No breaking changes
- Original functionality preserved
- Can be enhanced later

---

## 📈 Usage in Progressive Build

### Step 3: Pattern Recognition
**Uses**: error_learner.py, kb_wrapper.sh

### Step 4: Smart Git Add
**Uses**: gadd (already extracted!)

### Step 5: AI Provider Manager
**Uses**: ai_orchestrator_v2.py

### Step 6: Pre-Flight Checks
**Uses**: pre_commit_intelligence.py, pre_push_validator.py

### Step 7: Workflow Engine
**Uses**: workflow_learning_integration.sh

### Step 8: Code Quality
**Uses**: code_analysis.sh, code_review_unified.py

### Step 9: Self-Improvement
**Uses**: learning_acceleration.py, learning_dashboard.py

### Step 12: Health Checks
**Uses**: health_check.sh, monitoring_dashboard.py

### Step 18: Predictive Engine
**Uses**: predictive_engine.py, predictive_dashboard.py

---

## 🚀 Quick Start

### Add to PATH
```bash
export PATH="$PATH:/path/to/devflow-intelligence/shared-tools/git"
```

### Or Create Aliases
```bash
alias gadd='/path/to/devflow-intelligence/shared-tools/git/gadd'
```

### Or Use Directly
```bash
cd /path/to/devflow-intelligence
./shared-tools/git/gadd
```

---

## 📊 Extraction Metrics

### Current Status
- **Tools Extracted**: 1
- **Lines of Code**: 163
- **Confidence Average**: 93%
- **Time Saved**: ~4 hours (no rewriting)

### Target
- **Tools to Extract**: 20+
- **Lines of Code**: 5,000+
- **Time to Extract**: 3-4 hours
- **Time Saved**: 50+ hours

---

## 💡 Next Extractions (Priority Order)

### Batch 1: Core Utilities (30 min)
1. health_check.sh
2. error_learner.py
3. kb_wrapper.sh

### Batch 2: Git Intelligence (30 min)
1. git_intelligence_installer.sh
2. universal_wrapper.sh (ux)
3. pre_commit_intelligence.py

### Batch 3: Learning Systems (45 min)
1. learning_acceleration.py
2. predictive_engine.py
3. learning_dashboard.py

### Batch 4: Analysis & Monitoring (45 min)
1. code_analysis.sh
2. monitoring_dashboard.py
3. predictive_dashboard.py

---

## 🔍 Tool Details

### gadd (Git Add with Intelligence)

**Original Source**:
```
Project: dev-refactor
Path: /scripts/gadd
Confidence: 93%
Extracted: 2025-10-16
```

**Dependencies**:
- bash
- git
- grep
- Optional: ux (universal wrapper) for learning

**Key Functions**:
1. `analyze_unstaged_files()` - Main analysis function
2. `analyze_file_quick()` - Pattern matching for issues
3. `perform_intelligent_add()` - Execute git add with checks

**Issue Detection**:
- Shell scripts: unquoted variables, hardcoded secrets
- Python/SQL/R: unversioned data sources, hardcoded connections
- Config files: merge conflicts

**Interactive Flow**:
1. Scan unstaged files
2. Report issues
3. Ask for confirmation (y/N/r)
4. Execute or cancel

**Learning Integration**:
- Uses `ux` wrapper if available
- Tracks command execution
- Learns from outcomes

---

## 📝 Notes

### Modification Policy
- **Minimal changes** to extracted code
- **Document** any modifications
- **Preserve** original functionality
- **Test** before committing

### Testing
- Test each extracted tool
- Verify original functionality
- Check edge cases
- Document any issues

### Documentation
- Keep source attribution
- Document dependencies
- Provide usage examples
- Note any limitations

---

**Status**: 🚀 ACTIVE EXTRACTION  
**Progress**: 1/20+ tools  
**Next**: Extract Batch 1 (Core Utilities)  
**ETA**: 30 minutes
