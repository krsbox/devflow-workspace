import os
import json
from tinydb import TinyDB, Query
import sys

# --- Configuration ---
WORKSPACE_ROOT = "/media/sunil-kr/storage/workspace/"
DB_FILE = os.path.join(WORKSPACE_ROOT, "data", "repo_knowledgebase.json")

def display_repo_summary(repo):
    """Prints a summary of a single repository."""
    print(f"--- Repository: {repo.get('name', 'N/A')} ---")
    print(f"  Path: {repo.get('path', 'N/A')}")
    print(f"  Current Branch: {repo.get('current_branch', 'N/A')}")
    print(f"  Total Commits: {repo.get('total_commits', 'N/A')}")
    print(f"  Is Clean: {repo.get('is_clean', 'N/A')}")
    languages = repo.get('languages_detected', {{}})
    if languages:
        print(f"  Languages: {', '.join(languages.keys())}")
    frameworks = repo.get('frameworks_detected', [])
    if frameworks:
        print(f"  Frameworks: {', '.join(frameworks)}")
    print("-" * 30)

def main():
    if not os.path.exists(DB_FILE):
        print(f"Error: Knowledge base file not found at {DB_FILE}. Please run the generator first.")
        sys.exit(1)

    db = TinyDB(DB_FILE)
    Repo = Query()

    print("\nRepository Knowledge Base Browser")
    print("---------------------------------")

    # Get global info
    global_info = db.search(Repo.type == "global_info")
    if global_info:
        print(f"Git CLI Version: {global_info[0].get('git_cli_version', 'N/A')}")
    print("\nAvailable Commands:")
    print("  list          - List all repositories (summary)")
    print("  show <path>   - Show detailed info for a repository (partial path match)")
    print("  duplicates    - Show duplicate files by hash")
    print("  exit          - Exit the browser")
    print("---------------------------------")

    while True:
        try:
            command_input = input("> ").strip()
            if not command_input:
                continue

            command_parts = command_input.split(maxsplit=1)
            action = command_parts[0].lower()

            if action == "exit":
                break
            elif action == "list":
                repositories = db.search(Repo.type == "repository_info")
                if repositories:
                    for repo in repositories:
                        display_repo_summary(repo)
                else:
                    print("No repositories found in the knowledge base.")
            elif action == "show":
                if len(command_parts) < 2:
                    print("Usage: show <partial_repo_path>")
                    continue
                search_path = command_parts[1]
                # Search for repositories where 'path' or 'relative_path' contains the search_path
                results = db.search((Repo.type == "repository_info") & ((Repo.path.search(search_path)) | (Repo.relative_path.search(search_path))))
                if results:
                    for repo in results:
                        print(json.dumps(repo, indent=2))
                else:
                    print(f"No repository found matching '{search_path}'.")
            elif action == "duplicates":
                duplicate_info = db.search(Repo.type == "duplicate_info")
                if duplicate_info and duplicate_info[0].get("duplicate_files_by_hash"):
                    print(json.dumps(duplicate_info[0]["duplicate_files_by_hash"], indent=2))
                else:
                    print("No duplicate files found.")
            else:
                print("Unknown command. Use 'list', 'show <path>', 'duplicates', or 'exit'.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
