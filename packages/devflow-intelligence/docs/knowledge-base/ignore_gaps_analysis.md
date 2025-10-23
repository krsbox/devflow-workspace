# Ignore Gaps Analysis

This document analyzes the gaps in the current `.gitignore` logic across the workspace.

## Findings

After reviewing the untracked files in each repository, I have identified the following gaps:

1.  **Documentation Files:** Many repositories have untracked documentation files. We need a consistent strategy for handling these. It is recommended to version control most documentation, but temporary or generated documentation should be ignored.
2.  **GitHub Templates:** The `.github` directory with issue and PR templates in `progressive-build/devflow-intelligence` is untracked. These should be version-controlled.
3.  **Migration and Temporary Files:** The `coding-agent` and `todo-automator` projects have many temporary files related to migration and testing. These should be ignored.
4.  **Python Artifacts:** Python build and distribution artifacts like `*.egg-info/` are not consistently ignored.
5.  **Configuration Backups:** Backup files for configuration files (e.g., `pyproject.toml.backup`) are not ignored.
6.  **Model Caches:** Caches for machine learning models (e.g., `.models_cache.json`) are not ignored.

## Recommendations

I recommend the following additions to the `master.ignore` file:

```
# Documentation
*.tmp.md
*.temp.md

# Migration and Temporary Files
MIGRATION_NOTES.md
test_output.log
*.backup
Original/

# Python Artifacts
*.egg-info/

# Configuration Backups
*.backup

# Model Caches
.models_cache.json
```

## Proposal

I propose to update the `master.ignore` file with these new patterns.

Furthermore, to ensure consistency, I recommend that the `.gitignore` file in each project should be updated to be a copy of the `master.ignore` file. This will ensure that all projects follow the same ignore logic.

This can be done by running a script that copies the content of `master.ignore` to each project's `.gitignore` file.
