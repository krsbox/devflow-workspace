#!/usr/bin/env python3
"""
Fix Import Inconsistencies

Standardizes imports across the workspace to use proper package imports.
"""

import re
from pathlib import Path
from typing import List, Tuple

# Define import patterns to fix
IMPORT_FIXES = [
    # Fix: from code_review_toolkit -> from code_review_toolkit
    (
        r'from tools\.code_review_toolkit',
        'from code_review_toolkit'
    ),
    # Fix: import code_review_toolkit -> import code_review_toolkit
    (
        r'import tools\.code_review_toolkit',
        'import code_review_toolkit'
    ),
]


def fix_imports_in_file(file_path: Path) -> Tuple[bool, int]:
    """
    Fix imports in a single file.
    
    Returns:
        (changed, num_fixes): Whether file was changed and number of fixes
    """
    try:
        content = file_path.read_text()
        original_content = content
        num_fixes = 0
        
        for pattern, replacement in IMPORT_FIXES:
            new_content, count = re.subn(pattern, replacement, content)
            if count > 0:
                content = new_content
                num_fixes += count
        
        if content != original_content:
            file_path.write_text(content)
            return True, num_fixes
        
        return False, 0
    
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False, 0


def find_python_files(root: Path, exclude_dirs: List[str]) -> List[Path]:
    """Find all Python files, excluding specified directories."""
    python_files = []
    
    for py_file in root.rglob("*.py"):
        # Check if file is in excluded directory
        if any(excluded in py_file.parts for excluded in exclude_dirs):
            continue
        python_files.append(py_file)
    
    return python_files


def main():
    """Main execution."""
    workspace_root = Path("/media/sunil-kr/storage/workspace")
    
    # Directories to exclude
    exclude_dirs = [
        "archive",
        ".venv",
        "venv",
        "__pycache__",
        ".git",
        "build",
        "dist",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
    ]
    
    print("🔍 Finding Python files...")
    python_files = find_python_files(workspace_root, exclude_dirs)
    print(f"   Found {len(python_files)} Python files\n")
    
    print("🔧 Fixing imports...")
    total_files_changed = 0
    total_fixes = 0
    
    for py_file in python_files:
        changed, num_fixes = fix_imports_in_file(py_file)
        if changed:
            total_files_changed += 1
            total_fixes += num_fixes
            rel_path = py_file.relative_to(workspace_root)
            print(f"   ✓ {rel_path} ({num_fixes} fixes)")
    
    print(f"\n✅ Complete!")
    print(f"   Files changed: {total_files_changed}")
    print(f"   Total fixes: {total_fixes}")
    
    if total_files_changed == 0:
        print("   No import issues found!")


if __name__ == "__main__":
    main()
