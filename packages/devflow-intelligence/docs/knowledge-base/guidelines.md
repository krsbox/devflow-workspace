# Critical Guidelines

## 6.1. Development Workflow
1.  **Always use UV** - `uv run` for everything, no manual venv
2.  **Check shared-tools first** - 81K+ lines available for reuse
3.  **Progressive building** - Small validated steps, 85%+ confidence
4.  **Document as you go** - Never play catch-up
5.  **Test continuously** - Catch issues early
6.  **Track statistics** - Measure everything

## 6.2. Security & Safety
1.  **Never bare `except:`** - Always specify exception types
2.  **Always validate inputs** - Use input_validator module
3.  **Always use timeouts** - Use safe_subprocess module
4.  **Real encryption only** - Fernet, never hashes
5.  **Path traversal protection** - Validate all file paths
6.  **Comprehensive logging** - Log all errors

## 6.3. Code Reuse Strategy
1.  **Check existing code** - `shared-tools/code-review-toolkit/`
2.  **Use symlinks** - Zero-copy integration
3.  **Wrap, don't rewrite** - Create interfaces
4.  **Document reuse** - Track what's from where
5.  **Aim for 90%+ reuse** - Proven achievable
