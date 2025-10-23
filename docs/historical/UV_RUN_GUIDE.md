# 🚀 UV Run Guide - Modern Python Workflow

**Date**: October 16, 2025  
**Method**: `uv run` - Automatic dependency management

---

## ⚡ The Modern Way: `uv run`

No need to manually install dependencies or activate venvs!  
`uv run` handles everything automatically.

---

## 🎯 Quick Start

### Run Any Module
```bash
cd /media/sunil-kr/storage/workspace/progressive-build/devflow-intelligence

# Run with automatic dependency installation
uv run python src/core/safe_subprocess.py
uv run python src/core/input_validator.py
uv run python src/core/secret_manager.py
```

### Run Tests
```bash
# Run pytest (auto-installs if needed)
uv run pytest tests/ -v

# Run with coverage
uv run pytest tests/ -v --cov=src
```

### Run Interactive CLI
```bash
uv run python src/cli/interactive.py
```

---

## 💡 How It Works

`uv run` automatically:
1. ✅ Creates virtual environment (if needed)
2. ✅ Installs dependencies from `pyproject.toml`
3. ✅ Runs your command
4. ✅ Caches everything for speed

**No manual setup required!**

---

## 🎯 Common Commands

### Test Optimized Modules
```bash
# Safe subprocess wrapper
uv run python src/core/safe_subprocess.py

# Input validator
uv run python src/core/input_validator.py

# Secret manager (with encryption)
uv run python src/core/secret_manager.py
```

### Run Intelligence Features
```bash
# Code generator
uv run python src/intelligence/code_generator.py

# Pattern recognition
uv run python src/intelligence/pattern_recognition.py

# Knowledge base
uv run python src/intelligence/knowledge_base.py
```

### Run Automation
```bash
# Workflow engine
uv run python src/automation/workflow_engine.py

# Test generator
uv run python src/automation/test_generator.py

# Health monitor
uv run python src/automation/health_monitor.py
```

### Run Git Integration
```bash
# Smart git add
uv run python src/integrations/git/smart_add.py

# Safe merge
uv run python src/integrations/git/safe_merge.py
```

---

## 🧪 Testing

### Run All Tests
```bash
# Simple
uv run pytest

# Verbose
uv run pytest -v

# With coverage
uv run pytest --cov=src --cov-report=html

# Specific test file
uv run pytest tests/unit/test_knowledge_base.py -v
```

### Run Integration Tests
```bash
uv run python test_toolkit_integration.py
```

---

## 🔧 Development Commands

### Code Quality
```bash
# Format code
uv run black src/ tests/

# Lint code
uv run ruff check src/ tests/

# Type checking
uv run mypy src/
```

### Interactive Python
```bash
# Start Python with all dependencies
uv run python

# Then in Python:
>>> from src.core.secret_manager import SecretManager
>>> manager = SecretManager()
>>> manager.store_secret("test", "value")
```

---

## 📊 Examples

### Example 1: Test Secret Manager
```bash
uv run python << 'EOF'
from src.core.secret_manager import SecretManager

manager = SecretManager()

# Store secret
manager.store_secret("api_key", "secret-123")

# Retrieve secret
value = manager.get_secret("api_key")
print(f"✅ Retrieved: {value}")

# Get stats
print(f"📊 Stats: {manager.stats}")
EOF
```

### Example 2: Test Safe Subprocess
```bash
uv run python << 'EOF'
from src.core.safe_subprocess import safe_subprocess

# Run command with timeout
result = safe_subprocess.run(["echo", "Hello UV!"], timeout=5)

if result.success:
    print(f"✅ Output: {result.stdout}")
else:
    print(f"❌ Error: {result.stderr}")

# Get statistics
stats = safe_subprocess.get_statistics()
print(f"📊 Stats: {stats}")
EOF
```

### Example 3: Test Input Validator
```bash
uv run python << 'EOF'
from src.core.input_validator import InputValidator
from pathlib import Path

validator = InputValidator()

# Validate string
result = validator.validate_string("test", min_length=2, max_length=10)
print(f"String valid: {result.valid}")

# Validate path (with traversal protection)
result = validator.validate_path(
    "/tmp/test.txt",
    base_dir=Path("/tmp")
)
print(f"Path valid: {result.valid}")

# Try path traversal attack
result = validator.validate_path(
    "../../etc/passwd",
    base_dir=Path("/tmp")
)
print(f"Traversal blocked: {not result.valid}")
EOF
```

---

## 🚀 Advanced Usage

### Run with Specific Python Version
```bash
uv run --python 3.11 python src/core/safe_subprocess.py
```

### Run with Extra Dependencies
```bash
# Add dependencies on the fly
uv run --with pandas python analysis_script.py
```

### Run in Isolated Environment
```bash
# Fresh environment every time
uv run --isolated python src/core/secret_manager.py
```

---

## 📦 Dependency Management

### Add Dependency
```bash
# Edit pyproject.toml, then:
uv run python  # Auto-installs new deps
```

### Update Dependencies
```bash
uv sync
```

### Show Installed Packages
```bash
uv pip list
```

---

## 🎯 Workflow Examples

### Development Workflow
```bash
# 1. Make changes to code
vim src/core/secret_manager.py

# 2. Run tests
uv run pytest tests/unit/test_secret_manager.py -v

# 3. Format code
uv run black src/core/secret_manager.py

# 4. Run full test suite
uv run pytest -v
```

### Quick Testing Workflow
```bash
# Test a single function
uv run python -c "
from src.core.input_validator import InputValidator
v = InputValidator()
print(v.validate_string('test', min_length=2))
"
```

### CI/CD Workflow
```bash
# In CI pipeline
uv run pytest --cov=src --cov-report=xml
uv run black --check src/
uv run ruff check src/
```

---

## 💡 Pro Tips

### 1. **No Installation Needed**
```bash
# Just run - uv handles everything
uv run pytest
```

### 2. **Fast Caching**
```bash
# First run: installs dependencies
uv run pytest  # ~10 seconds

# Subsequent runs: uses cache
uv run pytest  # ~1 second
```

### 3. **Automatic Sync**
```bash
# Dependencies auto-sync from pyproject.toml
uv run python  # Always up to date
```

### 4. **Clean Environment**
```bash
# Each project has isolated dependencies
cd project1 && uv run python  # Uses project1 deps
cd project2 && uv run python  # Uses project2 deps
```

---

## 🔍 Troubleshooting

### Issue: Command Not Found
```bash
# Make sure you're in the project directory
cd /media/sunil-kr/storage/workspace/progressive-build/devflow-intelligence

# Then run
uv run python src/core/safe_subprocess.py
```

### Issue: Dependencies Not Installing
```bash
# Force sync
uv sync --reinstall

# Or clear cache
rm -rf .venv
uv run python  # Recreates everything
```

### Issue: Wrong Python Version
```bash
# Specify version
uv run --python 3.11 python script.py
```

---

## 📋 Comparison

### Old Way (Manual)
```bash
# Create venv
python -m venv venv

# Activate
source venv/bin/activate

# Install deps
pip install -r requirements.txt

# Run
python script.py

# Deactivate
deactivate
```

### New Way (UV Run)
```bash
# Just run!
uv run python script.py
```

**Result**: 5 steps → 1 step! 🚀

---

## 🎉 Benefits

### Speed
- ✅ 10-100x faster than pip
- ✅ Parallel downloads
- ✅ Smart caching

### Simplicity
- ✅ No manual venv management
- ✅ No activation/deactivation
- ✅ One command does everything

### Reliability
- ✅ Reproducible environments
- ✅ Locked dependencies
- ✅ Isolated per project

### Developer Experience
- ✅ Less cognitive load
- ✅ Faster iteration
- ✅ Modern workflow

---

## 🎯 Quick Reference

```bash
# Run module
uv run python src/module.py

# Run tests
uv run pytest

# Run with coverage
uv run pytest --cov=src

# Interactive Python
uv run python

# Format code
uv run black src/

# Type check
uv run mypy src/

# Install deps
uv sync

# Update deps
uv sync --upgrade
```

---

**Status**: ✅ Modern workflow ready  
**Method**: `uv run` for everything  
**Speed**: 10-100x faster  
**Simplicity**: One command  

**Just use `uv run` and forget about venv management!** 🚀
