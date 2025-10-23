Developer setup (quick)

This file describes the minimal steps to set up a development environment for running local checks and installing pre-commit hooks.

1. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dev dependencies (from `pyproject.toml` or manually)

```bash
# Example using pip (adjust to your workflow)
pip install --upgrade pip
pip install black==25.9.0 ruff==0.0.280 mypy==1.4.1 bandit==1.7.5 pre-commit pytest pytest-cov
```

3. Install pre-commit hooks

```bash
pre-commit install
pre-commit run --all-files
```

4. Run CI-style checks locally

```bash
black --check .
ruff check . --line-length 100
mypy .
bandit -r . -x .venv -x archive
pytest -q
```

Notes:
- The `pyproject.toml` contains centralized settings for `black`, `ruff`, and `mypy`. The pre-commit hooks are configured to align with those settings.
- Heavy checks like `mypy` and `bandit` are run in CI; pre-commit runs fast formatters/linters locally. Adjust the `.pre-commit-config.yaml` if you want a stricter local policy.
