# Integration Guide for DevFlow Tracker

This guide explains how to integrate your projects with the `devflow-tracker` central progress tracking system.

## 1. Installation

First, ensure you have `uv` installed. Then, install `devflow-tracker` in a virtual environment:

```bash
cd /media/sunil-kr/storage/workspace/devflow-tracker
uv venv
source .venv/bin/activate
uv pip install -e .
```

## 2. Scanning Projects

To scan your projects and update the central status, use the `devflow-tracker --scan` command, providing the absolute paths to the project directories you wish to scan.

**Example:** Scanning core DevFlow projects:

```bash
devflow-tracker --scan \
  --projects \
  /media/sunil-kr/storage/workspace/devflow-shared-tools \
  /media/sunil-kr/storage/workspace/devflow-wiki \
  /media/sunil-kr/storage/workspace/progressive-build \
  /media/sunil-kr/storage/workspace/shared-tools
```

**Note:** You can specify any number of project paths. The tracker will recursively find and parse all Markdown files (`.md`) within these directories.

## 3. Generating Reports

After scanning, you can generate a progress report using the `--report` flag:

```bash
devflow-tracker --report
```

This will display a summary of the scanned projects, their overall status, completion percentages, and details about the Markdown documents found.

## 4. Documenting Your Projects for Tracking

For `devflow-tracker` to effectively track your project's progress, ensure your Markdown files include:

### YAML Front Matter (Recommended)

Add a YAML front matter block at the top of your primary project Markdown files (e.g., `README.md`, `PROJECT_OVERVIEW.md`). This allows `devflow-tracker` to extract structured metadata.

**Example:**

```markdown
---
project_name: "My Awesome Project"
status: "In Progress"
last_updated: "2025-10-17"
tags: ["feature", "backend"]
confidence_level: "Medium"
remote_repository: "https://github.com/your-org/my-awesome-project"
---
# My Awesome Project

...
```

### Checklists

Use standard Markdown checklists (`- [ ]` or `- [x]`) to track tasks and features within your documents. `devflow-tracker` will parse these to calculate completion percentages.

**Example:**

```markdown
## Development Tasks

- [x] Implement user authentication
- [ ] Develop API endpoints
- [ ] Write unit tests
```

## 5. Self-Improvement & Feedback

`devflow-tracker` is designed to be self-improving. If you encounter issues or have suggestions for improving its tracking capabilities, please contribute to its development.

