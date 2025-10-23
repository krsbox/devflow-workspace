#!/usr/bin/env python3
"""
DevFlow Developer Setup Automation
One-command developer environment setup
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(cmd: str, description: str) -> bool:
    """Run command with progress indication"""
    print(f"🔄 {description}...")
    try:
        subprocess.run(cmd, shell=True, check=True, capture_output=True)
        print(f"✅ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        return False

def setup_environment():
    """Complete developer environment setup"""
    workspace_root = Path(__file__).parent.parent
    os.chdir(workspace_root)
    
    steps = [
        ("uv sync", "Installing dependencies"),
        ("uv run pre-commit install", "Setting up pre-commit hooks"),
        ("python scripts/workspace_health.py", "Running health check"),
        ("make test", "Running initial tests")
    ]
    
    print("🚀 DevFlow Developer Setup")
    print("=" * 30)
    
    for cmd, desc in steps:
        if not run_command(cmd, desc):
            print(f"\n❌ Setup failed at: {desc}")
            sys.exit(1)
    
    print("\n🎉 Setup Complete!")
    print("Ready to develop with DevFlow workspace")

if __name__ == "__main__":
    setup_environment()
