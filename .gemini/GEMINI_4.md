# DevFlow Workspace - Gemini Context

This document provides an overview of the DevFlow Workspace project, its technical stack, architecture, and the established collaborative workflow. It serves as a comprehensive guide for AI agents and human collaborators interacting with the project.

## Project Overview

The DevFlow Workspace is an AI-powered development automation platform built as a Python-based monorepo. It has undergone significant refactoring, consolidating multiple projects into a streamlined structure. The project emphasizes a "Progressive Build Methodology" with confidence-scored development, aiming for efficient and high-quality software delivery.

## Technical Stack and Architecture

### Core Technologies
-   **Language**: Python (supporting versions 3.10, 3.11, 3.12)
-   **Dependency Management**: `uv` (used for installing and resolving project and development dependencies)
-   **Testing**: `pytest` (with `pytest-cov` for coverage and `pytest-asyncio` for async tests)
-   **Code Quality**:
    -   `black` for code formatting
    -   `ruff` for linting
    -   `mypy` for static type checking
    -   `bandit` and `safety` for security scanning
    -   `radon` for code complexity analysis
    -   `defusedxml` for secure XML parsing (integrated as a dev dependency)
-   **Documentation**: `MkDocs` (used for `devflow-wiki` package)
-   **Containerization**: `Dockerfile` for a consistent Python environment.

### Monorepo Structure
The project is organized as a monorepo with the following key directories:
-   `packages/`: Contains core Python packages, including:
    -   `devflow-intelligence`: The main AI-powered platform.
    -   `devflow-shared-tools`: Reusable utilities.
    -   `devflow-tracker`: For project tracking.
    -   `devflow-wiki`: Documentation built with MkDocs.
-   `tools/`: Houses shared tools, suchs as `code-review-toolkit`.
-   `scripts/`: Contains utility scripts for development setup, import fixing, and workspace analytics.
-   `docs/`: Stores project documentation, including the collaborative workflow documents.

## Building and Running

The project utilizes a comprehensive `Makefile` for managing various development and maintenance tasks.

### Key Commands

-   **Setup Development Environment**:
    ```bash
    make install-dev
    # or use the automated script
    python scripts/dev_setup.py
    ```
-   **Install Production Dependencies**:
    ```bash
    make install
    ```
-   **Run All Tests**:
    ```bash
    make test
    ```
-   **Run Security Scan**:
    ```bash
    make security-scan
    ```
-   **Lint Code**:
    ```bash
    make lint
    ```
-   **Format Code**:
    ```bash
    make format
    ```
-   **Type Check Code**:
    ```bash
    make type-check
    ```
-   **Run All Quality Checks (Lint, Type-Check, Test)**:
    ```bash
    make check-all
    ```
-   **Build All Packages**:
    ```bash
    make build-all
    ```
-   **Serve Documentation Locally**:
    ```bash
    make docs-serve
    ```
-   **Show Workspace Status**:
    ```bash
    make status
    ```
-   **Full List of Commands**:
    ```bash
    make help
    ```

## Development Conventions and Collaborative Workflow

The project follows a structured collaborative workflow designed for transparency and efficiency, documented in `CONTRIBUTING.md`.

### Key Aspects of the Workflow:

-   **Improvement Proposals**: New features, bug fixes, or refactorings are proposed using markdown files in `docs/improvements/` based on `docs/improvements/TEMPLATE.md`. Each proposal includes an ID, Category, Status, Priority, Author, and Reviewers.
-   **Review and Approval**: Proposals undergo a review process where collaborators provide feedback in the "Discussion & History" section (signed with name and date) and signify approval by adding their name to the `Reviewers` field.
-   **Tracking**:
    -   **Progress Tracking**: Ongoing proposals are tracked in the `docs/IMPROVEMENTS.md` dashboard.
    -   **History Tracking**: Completed tasks are archived to `docs/history.json`, providing a structured record of resolved items.
-   **Communication**: Formal invitations, instructions, and requests to collaborators are logged in `docs/sent_communications.md`. A standardized invitation template (`docs/templates/INVITATION.md`) is available for consistent communication.
-   **Lazy Cleanup**: Completed proposal markdown files are renamed to `.deprecated.md` and their dashboard entries are removed only when explicitly triggered, allowing for a grace period before full deletion.
-   **Coding Standards**: Adherence to `black` for formatting, `ruff` for linting, and `mypy` for type checking is enforced.
-   **Collaborators**: Gemini, AmazonQ, Warp, Copilot.

This workflow ensures that all contributions are well-documented, discussed, tracked, and aligned with project standards.