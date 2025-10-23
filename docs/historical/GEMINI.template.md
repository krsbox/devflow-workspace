# Project: [Project Name]

**Status**: [Active/Legacy/In-Progress]
**Remote Repository**: [URL]
**Location**: [Path to project]

---

## 1. Project Overview

[A brief description of the project.]

---

## 2. Key Technologies

*   [List of technologies]

---

## 3. Development Workflow

### Installation

```bash
[Installation commands]
```

### Running

```bash
[Running commands]
```

### Testing

```bash
[Testing commands]
```

---

## 4. Coding Conventions

*   **Style Guide**: [e.g., PEP 8]
*   **Naming Conventions**: [e.g., snake_case]
*   **Commit Messages**: [e.g., Conventional Commits]
*   **Typing**: [e.g., Fully type-hinted]

---

## 5. API Key & Authentication

[Instructions on how to set up API keys and authentication.]

---

## 6. Modernization Recommendations

*   **Package Manager**: Use **UV exclusively** (10-100x faster than pip). Use `uv run` for all Python commands.
*   **Security**: Use **Fernet encryption** for API keys and other secrets. Avoid storing sensitive information in plain text files like `.env`.
*   **Error Handling**: Use **specific exception handling**. Avoid bare `except:` clauses.
*   **Logging**: Implement **comprehensive logging** for all error paths and important events.
*   **Input Validation**: **Validate all user inputs** to prevent security vulnerabilities like path traversal and injection attacks.
*   **Subprocess**: Use **safe subprocess execution** with timeouts to prevent hanging processes.
*   **Code Quality**:
    *   **Statistics**: Track metrics in all components for observability and optimization.
    *   **Documentation**: Maintain 100% documentation coverage with docstrings.
    *   **Testing**: Write comprehensive unit and integration tests.
    *   **Confidence**: Target an 85-95% confidence level for all code.

---
