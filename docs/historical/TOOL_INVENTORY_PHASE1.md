# Phase 1: Tool Inventory Report

**Date**: October 16, 2025  
**Status**: 📊 Complete  
**Projects Analyzed**: 9

---

## Executive Summary

This inventory identifies **200+ tools and scripts** across 9 projects. Significant duplication exists, particularly between `dev-refactor` and `unified-devflow` (which appear to share identical script directories), and consolidation opportunities in build/deployment scripts, linters, and utility tools.

### Key Findings

- **High Duplication**: `dev-refactor/dev-refactor-tools/scripts` and `unified-devflow/scripts` contain 120+ identical files
- **Safe Tools Identified**: ~60% of tools are safe to consolidate (linters, formatters, build scripts, utilities)
- **Risky Tools Identified**: ~15% perform complex code modifications (refactoring, redundancy removal)
- **Project-Specific**: ~25% are tightly coupled to specific projects

---

## Project-by-Project Breakdown

### 1. ai-orchestra

**Location**: `/media/sunil-kr/storage/workspace/Projects/ai-orchestra`

#### Tools Directory (`tools/`)
| Tool | Type | Purpose | Category |
|------|------|---------|----------|
| `audit_api_keys.py` | Security | Audits environment for unused API keys | ✅ SAFE |
| `check_usage_alerts.py` | Monitoring | Checks API usage alerts | ✅ SAFE |
| `key_rotation_reminder.py` | Security | Reminds about API key rotation | ✅ SAFE |
| `test_api_keys.py` | Testing | Tests API key validity | ✅ SAFE |
| `vscode_cleanup_extensions.sh` | Utility | Cleans up VSCode extensions | ✅ SAFE |
| `vscode_detect_large_dirs.py` | Utility | Detects large directories in VSCode | ✅ SAFE |

#### Scripts Directory (`scripts/`)
| Tool | Type | Purpose | Category |
|------|------|---------|----------|
| `backup.py` | Utility | Backup manager with incremental support | ✅ SAFE |
| `check_api_keys.py` | Security | API key validation | ✅ SAFE |
| `check_naming.py` | Linter | Checks naming conventions | ✅ SAFE |
| `code_review_unified.py` | Analysis | Unified code review tool | ✅ SAFE |
| `codebase-analyzer.py` | Analysis | Comprehensive codebase analysis | ✅ SAFE |
| `config_manager.py` | Utility | Configuration management | ✅ SAFE |
| `deps_check.py` | Dependency | Dependency checker | ✅ SAFE |
| `detect_redundancy.py` | Refactoring | **Detects and proposes refactoring for redundant code** | ⚠️ NOT SAFE |
| `dev.sh` | Development | Development workflow script | ✅ SAFE |
| `enforce_naming_conventions.py` | Linter | Enforces naming conventions | ✅ SAFE |
| `fix_style.sh` | Formatter | Style fixer | ✅ SAFE |
| `git-workflow-ai-orchestra.sh` | Git | Git workflow automation | ✅ SAFE |
| `git_progress_tracker.py` | Git | Tracks git progress | ✅ SAFE |
| `mise-secrets.sh` | Security | Manages mise secrets | ✅ SAFE |
| `monitor.py` | Monitoring | General monitoring | ✅ SAFE |
| `monitor_coordinator.py` | Monitoring | Coordinates monitoring tasks | ✅ SAFE |
| `monitor_errors.py` | Monitoring | Error monitoring | ✅ SAFE |
| `orchestra.py` | Orchestration | AI orchestra coordinator | 🔒 PROJECT-SPECIFIC |
| `orchestrate.py` | Orchestration | Orchestration logic | 🔒 PROJECT-SPECIFIC |
| `organize.py` | Refactoring | **Reorganizes files and updates imports** | ⚠️ NOT SAFE |
| `perf-monitor.py` | Monitoring | Performance monitoring | ✅ SAFE |
| `quality.py` | Analysis | Code quality checker | ✅ SAFE |
| `safe_merge.py` | Git | Safe merge utility | ✅ SAFE |
| `safe_rename.py` | Refactoring | **AST-based function/class renaming** | ⚠️ NOT SAFE |
| `secure-env.sh` | Security | Environment security setup | ✅ SAFE |
| `security_check.py` | Security | Security checker | ✅ SAFE |
| `workflow.py` | Workflow | Workflow management | ✅ SAFE |
| `workflow_backup.py` | Backup | Workflow-specific backup | ✅ SAFE |

**Makefile**: Present (build automation)

---

### 2. coding-agent

**Location**: `/media/sunil-kr/storage/workspace/Projects/coding-agent`

#### Tools Directory (`tools/`)
- **Empty directory** - No tools present

**Makefile**: Not present  
**pyproject.toml**: Present (Python dependency management)

---

### 3. coding-tools-wrapper

**Location**: `/media/sunil-kr/storage/workspace/Projects/coding-tools-wrapper`

#### Scripts Directory (`scripts/`)
| Tool | Type | Purpose | Category |
|------|------|---------|----------|
| `generate-docs-index.sh` | Documentation | Generates documentation index | ✅ SAFE |
| `migrate-docs.sh` | Documentation | Migrates documentation | ✅ SAFE |
| `setup-git-hooks.sh` | Git | Sets up git hooks | ✅ SAFE |

#### Bin Directory (`bin/`)
| Tool | Type | Purpose | Category |
|------|------|---------|----------|
| `automation` | CLI | Main automation CLI | 🔒 PROJECT-SPECIFIC |
| `automation-cli.js` | CLI | JavaScript automation CLI | 🔒 PROJECT-SPECIFIC |
| `automation-cli.py` | CLI | Python automation CLI | 🔒 PROJECT-SPECIFIC |
| `case-registry-admin.js` | Admin | Case registry administration | 🔒 PROJECT-SPECIFIC |
| `code_review_unified.py` | Analysis | Unified code review (duplicate) | ✅ SAFE |
| `next-steps.js` | Utility | Next steps helper | ✅ SAFE |
| `review-capabilities.js` | Analysis | Review capabilities checker | ✅ SAFE |
| `task-commands.js` | Task | Task command utilities | ✅ SAFE |

#### Root-Level Scripts
| Tool | Type | Purpose | Category |
|------|------|---------|----------|
| `deploy.sh` | Deployment | Deployment script | ✅ SAFE |
| `detect.sh` | Analysis | Detection script | ✅ SAFE |

**Makefile**: Present (comprehensive build automation)  
**pyproject.toml**: Present  
**Configuration**: `.eslintrc.json`, `.prettierrc.json` (linter/formatter configs)

---

### 4. dev-refactor

**Location**: `/media/sunil-kr/storage/workspace/Projects/dev-refactor/dev-refactor-tools`

#### Scripts Directory (`scripts/`)
**⚠️ CRITICAL FINDING**: This directory contains **120+ scripts** that are **IDENTICAL** to those in `unified-devflow/scripts/`

Key scripts include:
| Tool | Type | Purpose | Category |
|------|------|---------|----------|
| `backup.sh` | Backup | Backup utility | ✅ SAFE |
| `check_env.sh` | Environment | Environment checker | ✅ SAFE |
| `code_review_unified.py` | Analysis | Code review (duplicate) | ✅ SAFE |
| `dependency_update.sh` | Dependency | Dependency updater | ✅ SAFE |
| `detect_duplicates.sh` | Analysis | Duplicate detection | ✅ SAFE |
| `detect_unused.sh` | Analysis | Unused code detection | ✅ SAFE |
| `fix_permissions.sh` | Utility | Permission fixer | ✅ SAFE |
| `gadd` | Git | Intelligent git add | ✅ SAFE |
| `generate_docs.sh` | Documentation | Documentation generator | ✅ SAFE |
| `git_hook_installer.sh` | Git | Git hook installer | ✅ SAFE |
| `health_check.sh` | Monitoring | Health checker | ✅ SAFE |
| `mise_helper.sh` | Environment | Mise helper | ✅ SAFE |
| `mise_integration.sh` | Environment | Mise integration | ✅ SAFE |
| `monitoring.sh` | Monitoring | Monitoring script | ✅ SAFE |
| `optimize.sh` | Optimization | Optimization script | ✅ SAFE |
| `production_readiness.sh` | Deployment | Production readiness checker | ✅ SAFE |
| `refactor_advanced.sh` | Refactoring | **Advanced refactoring** | ⚠️ NOT SAFE |
| `refactor_ai.sh` | Refactoring | **AI-powered refactoring** | ⚠️ NOT SAFE |
| `rope_refactor.py` | Refactoring | **Rope-based refactoring** | ⚠️ NOT SAFE |
| `setup_mise.sh` | Environment | Mise setup | ✅ SAFE |
| `verify_setup.sh` | Verification | Setup verification | ✅ SAFE |

**Python Scripts** (AI/ML/Analysis):
- `ai_chat_interface.py`, `ai_log_analyzer.py`, `ai_orchestrator_v2.py`
- `automated_correction.py`, `error_learner.py`, `intelligent_suggestions.py`
- `learning_acceleration.py`, `predictive_engine.py`, `reality_checker.py`
- Multiple dashboard scripts (`dashboard_server.py`, `enhanced_dashboard.py`, etc.)

**Makefile**: Not present  
**mise.toml**: Present (environment management)

---

### 5. devflow-complete

**Location**: `/media/sunil-kr/storage/workspace/Projects/devflow-complete`

#### Root-Level Scripts
| Tool | Type | Purpose | Category |
|------|------|---------|----------|
| `ai-consolidator.sh` | Consolidation | AI-powered consolidation | ⚠️ NOT SAFE |
| `ai-smart-consolidator.js` | Consolidation | Smart consolidation | ⚠️ NOT SAFE |
| `consolidate-master.sh` | Consolidation | Master consolidation script | ⚠️ NOT SAFE |
| `consolidate-ultimate.sh` | Consolidation | Ultimate consolidation | ⚠️ NOT SAFE |
| `devflow.sh` | Workflow | DevFlow workflow | 🔒 PROJECT-SPECIFIC |
| `file-history.sh` | Git | File history tracker | ✅ SAFE |
| `reality-check.sh` | Validation | Reality checker | ✅ SAFE |

**Note**: This project appears to be focused on consolidation tools themselves.

---

### 6. devflow-ecosystem

**Location**: `/media/sunil-kr/storage/workspace/Projects/devflow-ecosystem`

#### Tools Directory (`tools/`)
- **Empty directory** - No tools present

---

### 7. todo-automator

**Location**: `/media/sunil-kr/storage/workspace/Projects/todo-automator`

#### Root-Level Scripts
| Tool | Type | Purpose | Category |
|------|------|---------|----------|
| `install_commit_hook.sh` | Git | Installs commit hooks | ✅ SAFE |
| `monitor` | Monitoring | Todo monitoring | 🔒 PROJECT-SPECIFIC |
| `setup_cron.sh` | Automation | Cron setup | ✅ SAFE |
| `test_cli.sh` | Testing | CLI testing | ✅ SAFE |

**pyproject.toml**: Present

---

### 8. unified-devflow

**Location**: `/media/sunil-kr/storage/workspace/Projects/unified-devflow`

#### Scripts Directory (`scripts/`)
**⚠️ DUPLICATE**: Contains the same 120+ scripts as `dev-refactor/dev-refactor-tools/scripts/`

See section 4 (dev-refactor) for complete list.

**mise.toml**: Present  
**pyproject.toml**: Present

---

### 9. unified-project

**Location**: `/media/sunil-kr/storage/workspace/Projects/unified-project`

#### Tools Directory (`tools/`)
| Tool | Type | Purpose | Category |
|------|------|---------|----------|
| `consolidate-master.sh` | Consolidation | Master consolidation | ⚠️ NOT SAFE |
| `consolidate-ultimate.sh` | Consolidation | Ultimate consolidation | ⚠️ NOT SAFE |
| `consolidate.sh` | Consolidation | Basic consolidation | ⚠️ NOT SAFE |
| `inventory-user-files.sh` | Utility | File inventory | ✅ SAFE |

#### Scripts Directory (`scripts/`)
| Tool | Type | Purpose | Category |
|------|------|---------|----------|
| `ai-context-enhanced.sh` | AI | Enhanced AI context | 🔒 PROJECT-SPECIFIC |
| `ai-context-unified.sh` | AI | Unified AI context | 🔒 PROJECT-SPECIFIC |
| `ai-context.sh` | AI | AI context manager | 🔒 PROJECT-SPECIFIC |
| `main.sh` | Workflow | Main workflow script | 🔒 PROJECT-SPECIFIC |
| `task-manager.sh` | Task | Task management | ✅ SAFE |

---

## Categorization Summary

### ✅ SAFE TO CONSOLIDATE (~115 tools)

**Note**: After detailed review, 5 tools were reclassified from SAFE to NOT SAFE. See `TOOL_INVENTORY_REVIEW.md` for details.

**Linters & Formatters**:
- `check_naming.py`, `enforce_naming_conventions.py`
- `fix_style.sh`
- ESLint/Prettier configurations

**Build & Deployment**:
- Makefiles (3 projects)
- `deploy.sh`, `production_readiness.sh`
- `setup_mise.sh`, `mise_helper.sh`, `mise_integration.sh`

**Dependency Management**:
- `deps_check.py`, `dependency_update.sh`
- `pyproject.toml` management tools

**Git Utilities**:
- `gadd`, `git_hook_installer.sh`, `git_intelligence_installer.sh`
- `safe_merge.py`, `file-history.sh`
- `install_commit_hook.sh`, `setup-git-hooks.sh`

**Monitoring & Analysis**:
- `monitor.py`, `monitor_coordinator.py`, `monitor_errors.py`
- `perf-monitor.py`, `health_check.sh`
- `check_env.sh`, `verify_setup.sh`
- `codebase-analyzer.py`, `code_analysis.sh`
- `detect_duplicates.sh`, `detect_unused.sh`

**Security**:
- `audit_api_keys.py`, `check_api_keys.py`, `test_api_keys.py`
- `key_rotation_reminder.py`, `check_usage_alerts.py`
- `secure-env.sh`, `security_check.py`

**Documentation**:
- `generate_docs.sh`, `generate_documentation.sh`
- `generate-docs-index.sh`, `migrate-docs.sh`

**Backup & Utilities**:
- `backup.py`, `backup.sh`, `workflow_backup.py`
- `fix_permissions.sh`, `optimize.sh`

**Testing**:
- `test_cli.sh`, `advanced_testing.sh`

**Workflow Management**:
- `workflow.py`, `task-manager.sh`
- `progress_tracker.sh`, `milestone_tracker.sh`

### ⚠️ NOT SAFE TO CONSOLIDATE (~35 tools)

**Refactoring Tools**:
- `detect_redundancy.py` - Detects and proposes code refactoring
- `organize.py` - Reorganizes files and updates imports (reclassified)
- `safe_rename.py` - AST-based function/class renaming (reclassified)
- `refactor_advanced.sh` - Advanced refactoring operations
- `refactor_ai.sh` - AI-powered refactoring
- `rope_refactor.py` - Rope-based Python refactoring

**Consolidation Tools**:
- `ai-consolidator.sh`, `ai-smart-consolidator.js`
- `consolidate-master.sh`, `consolidate-ultimate.sh`, `consolidate.sh`

**Code Modification**:
- `automated_correction.py` - Automated code corrections
- `update_imports.sh` - Import statement modifications

### 🔒 PROJECT-SPECIFIC (~50 tools)

**AI Orchestra**:
- `orchestra.py`, `orchestrate.py`

**Coding Tools Wrapper**:
- `automation`, `automation-cli.js`, `automation-cli.py`
- `case-registry-admin.js`

**Unified Project**:
- `ai-context*.sh` scripts (3 variants)
- `main.sh`

**DevFlow Complete**:
- `devflow.sh`

**Todo Automator**:
- `monitor` (todo-specific)

**AI/ML Components**:
- Various AI orchestrators, chat interfaces, predictive engines
- Learning systems, dashboards

---

## Duplication Analysis

### Critical Duplicates

1. **dev-refactor vs unified-devflow**: 120+ identical scripts
   - **Recommendation**: These should be immediately deduplicated

2. **code_review_unified.py**: Appears in 3 projects
   - `ai-orchestra/scripts/`
   - `coding-tools-wrapper/bin/`
   - `dev-refactor/dev-refactor-tools/scripts/`

3. **Consolidation scripts**: Multiple variants across projects
   - `consolidate-master.sh` (devflow-complete, unified-project)
   - `consolidate-ultimate.sh` (devflow-complete, unified-project)
   - `consolidate.sh` (unified-project)

4. **Backup utilities**: Multiple implementations
   - `backup.py` (ai-orchestra)
   - `backup.sh` (dev-refactor, unified-devflow)
   - `workflow_backup.py` (ai-orchestra)

5. **Git hooks**: Duplicate installers
   - `git_hook_installer.sh` (dev-refactor, unified-devflow)
   - `install_commit_hook.sh` (todo-automator)
   - `setup-git-hooks.sh` (coding-tools-wrapper)

6. **Mise integration**: Multiple implementations
   - `mise_helper.sh`, `mise_integration.sh`, `setup_mise.sh`

---

## Configuration Files

### Linter/Formatter Configs
- **ESLint**: `coding-tools-wrapper/.eslintrc.json`
- **Prettier**: `coding-tools-wrapper/.prettierrc.json`
- **Ruff**: Multiple `.ruff_cache/` directories

### Build Configs
- **Makefiles**: 3 projects (ai-orchestra, coding-tools-wrapper, bats-core test libs)
- **pyproject.toml**: 6 projects
- **mise.toml**: 3 projects (dev-refactor, unified-devflow)

### Environment
- **`.env.example`**: Multiple projects
- **`.env.production`**: coding-tools-wrapper, dev-refactor

---

## Recommendations for Phase 2

### High Priority Consolidations

1. **Immediate Deduplication**:
   - Merge `dev-refactor/dev-refactor-tools/scripts/` and `unified-devflow/scripts/`
   - Consolidate `code_review_unified.py` (3 copies)

2. **Git Utilities Package**:
   - `gadd`, git hook installers, `safe_merge.py`
   - `file-history.sh`

3. **Security Tools Package**:
   - All API key management tools
   - `secure-env.sh`, `security_check.py`

4. **Monitoring Package**:
   - All monitor*.py/sh scripts
   - Health checkers, performance monitors

5. **Build & Deployment Package**:
   - Makefiles (create shared template)
   - Deployment scripts
   - Production readiness checkers

6. **Environment Management Package**:
   - All mise-related scripts
   - `check_env.sh`, `verify_setup.sh`
   - Environment managers

### Medium Priority

7. **Documentation Tools**:
   - All doc generation scripts

8. **Backup Utilities**:
   - Unified backup manager

9. **Code Quality Tools**:
   - Linters, formatters, analyzers (non-modifying)

### Exclude from Consolidation

- All refactoring tools (`detect_redundancy.py`, `rope_refactor.py`, etc.)
- All consolidation tools (ironic, but these are risky)
- Project-specific orchestrators and CLIs
- AI/ML learning systems

---

## Next Steps

1. **Review & Approval**: Please review this inventory and approve the categorization
2. **Phase 2 Planning**: Design shared package structure for safe tools
3. **Migration Strategy**: Define phased migration plan starting with highest-priority duplicates

---

**End of Phase 1 Report**
