#!/usr/bin/env python3
"""
Simple archiver used by GitHub Actions.
On a merged PR, this script parses the PR body for lines like "Implements: ID"
and performs the following for each ID found:
 - Find the matching file in docs/improvements/ (by prefix ID-)
 - Append an entry to docs/history.json (id, title, category, author, reviewers, completion_date)
 - Rename the proposal file to .deprecated.md
 - Update docs/IMPROVEMENTS.md to mark completed (append if not found)

This script is intentionally small and defensive.
"""
import argparse
import json
import os
import re
import shutil
from datetime import datetime, timezone


IMPROVEMENTS_DIR = "docs/improvements"
HISTORY_FILE = "docs/history.json"
IMPROVEMENTS_DASHBOARD = "docs/IMPROVEMENTS.md"


def find_proposal_file(proj_root, proposal_id):
    d = os.path.join(proj_root, IMPROVEMENTS_DIR)
    for fname in os.listdir(d):
        if fname.startswith(proposal_id + "-") and fname.endswith(".md"):
            return os.path.join(d, fname)
    return None


def parse_proposal_metadata(path):
    """Extract metadata from a proposal file with error handling."""
    meta = {"id": None, "title": None, "category": None, "author": None, "reviewers": []}
    
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except Exception as e:
        print(f"Warning: Could not read {path}: {e}")
        return meta

    m = re.search(r"^#\s+Improvement Proposal:\s*(.+)$", text, flags=re.MULTILINE)
    if m:
        meta["title"] = m.group(1).strip()
    m = re.search(r"^- \*\*ID\*\*:\s*(.+)$", text, flags=re.MULTILINE)
    if m:
        meta["id"] = m.group(1).strip()
    m = re.search(r"^- \*\*Category\*\*:\s*(.+)$", text, flags=re.MULTILINE)
    if m:
        meta["category"] = m.group(1).strip()
    m = re.search(r"^- \*\*Author\*\*:\s*(.+)$", text, flags=re.MULTILINE)
    if m:
        meta["author"] = m.group(1).strip()
    m = re.search(r"^- \*\*Reviewers\*\*:\s*(.+)$", text, flags=re.MULTILINE)
    if m:
        rev = m.group(1).strip()
        meta["reviewers"] = [r.strip() for r in re.split(r",|;", rev) if r.strip()]
    return meta


def append_history_entry(proj_root, entry):
    """Add an entry to history.json with proper error handling and duplicate prevention."""
    path = os.path.join(proj_root, HISTORY_FILE)
    ensure_directory(path)

    try:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    data = []
        else:
            data = []
            
        # Don't duplicate entries
        if not any(x.get("id") == entry["id"] for x in data):
            data.append(entry)
            
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
                f.write("\n")  # End with newline
    except Exception as e:
        print(f"Warning: Could not update {path}: {e}")


def mark_proposal_deprecated(proposal_path):
    new_path = proposal_path + ".deprecated.md"
    shutil.move(proposal_path, new_path)
    return new_path


TABLE_HEADER = """| ID | Title | Category | Status | Link |
|---|---|---|---|---|"""

def ensure_directory(path: str) -> None:
    """Create directory if it doesn't exist."""
    os.makedirs(os.path.dirname(path), exist_ok=True)

def update_dashboard(proj_root, meta, deprecated_path):
    """Update the IMPROVEMENTS.md dashboard with proper table formatting."""
    dash = os.path.join(proj_root, IMPROVEMENTS_DASHBOARD)
    ensure_directory(dash)
    
    try:
        if os.path.exists(dash):
            with open(dash, "r", encoding="utf-8") as f:
                lines = f.readlines()
        else:
            lines = ["# DevFlow Improvement Proposals\n\n", 
                    "This document tracks all proposed, ongoing, and completed improvements.\n\n",
                    TABLE_HEADER + "\n"]

        # Remove existing entry if found
        lines = [l for l in lines if not l.startswith(f"| {meta['id']} |")]
        
        # Add deprecated status line 
        rel_path = os.path.relpath(deprecated_path, os.path.dirname(dash))
        status_line = (f"| {meta['id']} | {meta.get('title', '(no title)')} | "
                    f"{meta.get('category', '-')} | Deprecated | [{os.path.basename(deprecated_path)}]"
                    f"({rel_path}) |\n")

        # Find table and insert after header
        try:
            header_idx = next(i for i, l in enumerate(lines) if TABLE_HEADER in l)
            lines.insert(header_idx + 1, status_line)
        except StopIteration:
            lines.extend([TABLE_HEADER + "\n", status_line])

        with open(dash, "w", encoding="utf-8") as f:
            f.writelines(lines)
    except Exception as e:
        print(f"Warning: Could not update {dash}: {e}")


def run(proj_root, pr_body):
    ids = re.findall(r"Implements:\s*([A-Za-z0-9\-]+)", pr_body)
    if not ids:
        print("No Implements: <ID> directives found in PR body.")
        return 0
    for pid in ids:
        print(f"Processing {pid}")
        prop = find_proposal_file(proj_root, pid)
        if not prop:
            print(f"Proposal file for {pid} not found; skipping.")
            continue
        meta = parse_proposal_metadata(prop)
        entry = {
            "id": meta.get("id") or pid,
            "title": meta.get("title"),
            "category": meta.get("category"),
            "author": meta.get("author"),
            "reviewers": meta.get("reviewers"),
            "completion_date": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        append_history_entry(proj_root, entry)
        newpath = mark_proposal_deprecated(prop)
        update_dashboard(proj_root, meta, newpath)
        print(f"Archived {pid} -> {newpath}")
    return 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", default=".")
    p.add_argument("--pr-body", default="")
    args = p.parse_args()
    proj_root = args.root
    pr_body = args.pr_body
    return run(proj_root, pr_body)


if __name__ == "__main__":
    raise SystemExit(main())
