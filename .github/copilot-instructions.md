# Copilot Instructions for AI Coding Agents

## Big Picture Architecture
- The workspace is organized into multiple packages under `project/packages/`, each serving a distinct role in the DevFlow Intelligence ecosystem (e.g., `devflow-intelligence`, `devflow-shared-tools`, `devflow-tracker`, `devflow-wiki`).
- Central themes: AI-powered development workflows, automation, code review, and documentation consolidation.
- Key data and documentation live in `project/data/` and `project/docs/`.
- Most automation and orchestration logic is Python-based, with supporting Bash scripts for health checks and workflow automation.

## Developer Workflows
- **Build & Install**: Use `Makefile` or activate Python virtual environments and install with `uv pip install -e .` (see package READMEs).
- **Testing**: Run test scripts (e.g., `test_toolkit_integration.py`) or use `run_all_tests.sh` in `project/scripts/`.
- **Health Checks**: Execute `health_check.sh` from `devflow-shared-tools/automation/` for system diagnostics.
- **Code Review**: Use the Code Review Toolkit (`code_review_toolkit.py`) with custom rules (see `custom_rules.json`). Example:
  ```python
  engine = CustomRuleEngine(rules_file="my_rules.json")
  findings = engine.review_directory("src/")
  ```
- **Git Automation**: Use custom scripts like `gadd` for advanced git operations (see `devflow-shared-tools/git/`).

## Project-Specific Conventions
- Documentation is extensive and versioned; always update relevant `README.md` and summary files when making changes.
- Data flows and knowledge bases are managed in JSON files under `project/data/`.
- Python modules may use dynamic imports and custom rule engines for extensibility.
- Bash scripts are used for automation and monitoring; prefer these over manual steps when available.

## Integration Points & Dependencies
- External dependencies are managed via `requirements.txt` and `pyproject.toml` in each package.
- Cross-component communication is typically via shared data files or orchestrator scripts.
- Refer to `docs/IMPROVEMENTS.md`, `docs/DEPENDENCY_STRATEGY.md`, and package-level `README.md` for integration details.

## Key Files & Directories
- `project/packages/devflow-intelligence/` — Core AI orchestration logic
- `project/packages/devflow-shared-tools/` — Automation, code review, git tools
- `project/packages/devflow-tracker/` — Progress tracking and documentation
- `project/data/` — Knowledge bases and workflow data
- `project/scripts/` — CLI tools and automation scripts
- `project/docs/` — Architecture, improvements, and historical context

## Collaborative Workflow Integration

### ✅ Completed Actions:
1. **Created invitation document**: `docs/invitations/copilot-workflow-discussion.md`
   - Structured discussion about collaborative workflow
   - References key documentation (CONTRIBUTING.md, AGENTS.md)
   - Outlines specific discussion points

2. **Logged communication**: Updated `docs/sent_communications.md`
   - Added entry for the Copilot invitation
   - Maintained chronological order

### 📋 Next Steps:
- Review the collaborative workflow invitation in `docs/invitations/copilot-workflow-discussion.md`
- Follow the established improvement proposal process documented in `CONTRIBUTING.md`
- Provide feedback on workflow integration and best practices
- Document any outcomes following the established workflow process

## Example: Running a Health Check
```bash
cd project/packages/devflow-shared-tools/automation
bash health_check.sh
```

## Example: Installing a Package
```bash
cd project/packages/devflow-tracker
source .venv/bin/activate
uv pip install -e .
```

---
For further details, consult the relevant `README.md` and summary files in each package and the main `project/docs/` directory.
