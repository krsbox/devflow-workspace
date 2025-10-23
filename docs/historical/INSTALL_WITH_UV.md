# 🚀 Installation with UV

**Package Manager**: UV (fast Python package installer)  
**Date**: October 16, 2025

---

## 📦 Quick Install

### 1. Install Dependencies
```bash
cd /media/sunil-kr/storage/workspace/progressive-build/devflow-intelligence

# Option A: Install to system (recommended for single-user)
uv pip install --system cryptography pytest psutil

# Option B: Create virtual environment first
uv venv
source .venv/bin/activate  # or: . .venv/bin/activate
uv pip install cryptography pytest psutil
```

### 2. Verify Installation
```bash
# Test cryptography
python3 -c "from cryptography.fernet import Fernet; print('✅ Cryptography installed')"

# Test pytest
python3 -c "import pytest; print('✅ Pytest installed')"

# Test psutil
python3 -c "import psutil; print('✅ Psutil installed')"
```

### 3. Test Optimized Modules
```bash
# Test safe subprocess
python3 src/core/safe_subprocess.py

# Test input validator
python3 src/core/input_validator.py

# Test secret manager (now with real encryption!)
python3 src/core/secret_manager.py
```

---

## 📋 Full Dependency List

### Core Dependencies
```bash
# Security & Encryption
uv pip install cryptography

# Testing
uv pip install pytest pytest-cov

# System Monitoring
uv pip install psutil
```

### Optional Dependencies
```bash
# For web dashboard (future)
uv pip install --system flask fastapi uvicorn

# For async operations (future)
uv pip install --system aiofiles

# For advanced analytics (future)
uv pip install --system pandas matplotlib
```

---

## 🔧 Development Setup

### Complete Dev Environment
```bash
cd devflow-intelligence

# Install all dependencies
uv pip install \
    cryptography \
    pytest \
    pytest-cov \
    psutil \
    black \
    flake8 \
    mypy

# Verify installation
python3 -c "
from cryptography.fernet import Fernet
import pytest
import psutil
print('✅ All dependencies installed!')
"
```

---

## 🎯 Quick Start After Install

### 1. Run Tests
```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=src --cov-report=html
```

### 2. Test Toolkit Integration
```bash
python3 test_toolkit_integration.py
```

### 3. Try New Features
```bash
# Safe subprocess
python3 -c "
from src.core.safe_subprocess import safe_subprocess
result = safe_subprocess.run(['echo', 'Hello UV!'])
print(result.stdout)
"

# Input validation
python3 -c "
from src.core.input_validator import InputValidator
validator = InputValidator()
result = validator.validate_string('test', min_length=2)
print(f'Valid: {result.valid}')
"

# Secret manager with encryption
python3 -c "
from src.core.secret_manager import SecretManager
manager = SecretManager()
manager.store_secret('test_key', 'secret_value')
value = manager.get_secret('test_key')
print(f'Retrieved: {value}')
"
```

---

## 📊 Verify Optimizations

### Check Security Improvements
```bash
# Test encryption (should work now!)
python3 << 'EOF'
from src.core.secret_manager import SecretManager

manager = SecretManager()

# Store and retrieve
manager.store_secret("api_key", "super-secret-123")
retrieved = manager.get_secret("api_key")

if retrieved == "super-secret-123":
    print("✅ Encryption/Decryption working!")
else:
    print("❌ Encryption broken")
EOF
```

### Check Subprocess Safety
```bash
# Test timeout protection
python3 << 'EOF'
from src.core.safe_subprocess import safe_subprocess

# This should timeout after 1 second
result = safe_subprocess.run(["sleep", "10"], timeout=1)

if not result.success:
    print("✅ Timeout protection working!")
else:
    print("❌ Timeout not working")
EOF
```

### Check Input Validation
```bash
# Test path traversal protection
python3 << 'EOF'
from src.core.input_validator import InputValidator
from pathlib import Path

validator = InputValidator()

# Try path traversal attack
result = validator.validate_path(
    "../../../etc/passwd",
    base_dir=Path("/tmp")
)

if not result.valid:
    print("✅ Path traversal protection working!")
    print(f"   Errors: {result.errors}")
else:
    print("❌ Path traversal not blocked")
EOF
```

---

## 🚀 Production Deployment

### 1. Create Virtual Environment (Optional)
```bash
# Create venv
python3 -m venv venv

# Activate
source venv/bin/activate

# Install with uv
uv pip install cryptography pytest psutil
```

### 2. Install in Production
```bash
# Production dependencies only
uv pip install cryptography psutil

# Skip dev dependencies
# (no pytest, black, etc.)
```

### 3. Configure Logging
```bash
# Create logging config
cat > logging.conf << 'EOF'
[loggers]
keys=root

[handlers]
keys=console,file

[formatters]
keys=detailed

[logger_root]
level=INFO
handlers=console,file

[handler_console]
class=StreamHandler
level=INFO
formatter=detailed
args=(sys.stdout,)

[handler_file]
class=FileHandler
level=DEBUG
formatter=detailed
args=('devflow.log', 'a')

[formatter_detailed]
format=%(asctime)s - %(name)s - %(levelname)s - %(message)s
EOF
```

---

## 🔍 Troubleshooting

### Issue: Cryptography Not Installing
```bash
# Install build dependencies first
sudo apt-get install build-essential libssl-dev libffi-dev python3-dev

# Then install cryptography
uv pip install cryptography
```

### Issue: Permission Denied
```bash
# Use --user flag
uv pip install --user cryptography pytest psutil

# Or use virtual environment
python3 -m venv venv
source venv/bin/activate
uv pip install cryptography pytest psutil
```

### Issue: UV Not Found
```bash
# Install uv first
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or with pip
pip install uv

# Verify
uv --version
```

---

## 📦 Alternative: Requirements File

### Create requirements.txt
```bash
cat > requirements.txt << 'EOF'
# Core dependencies
cryptography>=41.0.0
pytest>=7.4.0
pytest-cov>=4.1.0
psutil>=5.9.0

# Optional
# flask>=3.0.0
# fastapi>=0.104.0
# pandas>=2.1.0
EOF
```

### Install from requirements.txt
```bash
uv pip install -r requirements.txt
```

---

## ✅ Verification Checklist

After installation, verify everything works:

- [ ] Cryptography installed: `python3 -c "from cryptography.fernet import Fernet"`
- [ ] Pytest installed: `python3 -c "import pytest"`
- [ ] Psutil installed: `python3 -c "import psutil"`
- [ ] Safe subprocess works: `python3 src/core/safe_subprocess.py`
- [ ] Input validator works: `python3 src/core/input_validator.py`
- [ ] Secret manager works: `python3 src/core/secret_manager.py`
- [ ] Tests pass: `pytest tests/ -v`
- [ ] Toolkit integration works: `python3 test_toolkit_integration.py`

---

## 🎯 Quick Commands

```bash
# One-liner install (system-wide)
uv pip install --system cryptography pytest psutil

# One-liner install (with venv)
uv venv && source .venv/bin/activate && uv pip install cryptography pytest psutil

# One-liner test
pytest tests/ -v && python3 test_toolkit_integration.py

# One-liner verify
python3 -c "from cryptography.fernet import Fernet; from src.core.secret_manager import SecretManager; print('✅ Ready!')"
```

---

**Status**: 📦 Ready for UV installation  
**Dependencies**: 3 core packages  
**Time**: ~30 seconds with UV  
**Next**: Run tests and verify! 🚀
