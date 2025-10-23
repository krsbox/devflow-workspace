#!/usr/bin/env python3
"""
Shared Ignore Patterns

This module provides a centralized way to handle ignore patterns from .gitignore and .geminiignore files.
"""

import os
from pathlib import Path
from typing import List, Optional

import pathspec

def find_project_root(start_path: Optional[Path] = None) -> Optional[Path]:
    """Find the project root by looking for a .git directory."""
    if start_path is None:
        start_path = Path.cwd()
    current_path = start_path.resolve()
    while True:
        if (current_path / ".git").is_dir():
            return current_path
        if current_path.parent == current_path:
            return None
        current_path = current_path.parent

def get_ignore_patterns(project_root: Path) -> List[str]:
    """Get ignore patterns from .gitignore and .geminiignore files."""
    ignore_patterns = []
    for ignore_file_name in [".gitignore", ".geminiignore"]:
        ignore_file = project_root / ignore_file_name
        if ignore_file.is_file():
            with open(ignore_file, "r") as f:
                ignore_patterns.extend(f.read().splitlines())
    return ignore_patterns

def is_ignored(filepath: Path) -> bool:
    """Check if a file should be ignored."""
    project_root = find_project_root()
    if project_root is None:
        return False
    ignore_patterns = get_ignore_patterns(project_root)
    spec = pathspec.PathSpec.from_lines("gitwildmatch", ignore_patterns)
    return spec.match_file(str(filepath.relative_to(project_root)))