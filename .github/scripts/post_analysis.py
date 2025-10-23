#!/usr/bin/env python3
"""
Posts AI analysis results to GitHub PR.

This script:
1. Reads analysis results from JSON
2. Formats a clear PR comment with findings
3. Adds appropriate labels
4. Requests reviews based on analysis
"""
import argparse
import json
import os
from typing import Dict, List, Set

from github import Github
from github.PullRequest import PullRequest

def format_analysis_comment(results: Dict) -> str:
    """Format analysis results into a clear PR comment."""
    lines = ["## 🤖 AI Contribution Analysis\n"]
    
    # Overall summary
    files_analyzed = len(results)
    ai_files = sum(1 for v in results.values() if v['ai_confidence'] > 0.5)
    lines.append(f"Analyzed {files_analyzed} files, {ai_files} likely AI-assisted.\n")
    
    # Security Issues
    security_issues = []
    for file, data in results.items():
        if data['security_issues']:
            security_issues.extend(f"- {issue} in `{file}`" 
                                 for issue in data['security_issues'])
    
    if security_issues:
        lines.append("\n### ⚠️ Security Considerations\n")
        lines.extend(security_issues)
        lines.append("\n⚠️ Security review required before merge.\n")
    
    # Documentation Coverage
    low_docs = [(f, data['doc_coverage']) 
                for f, data in results.items() 
                if data['doc_coverage'] < 0.8]
    
    if low_docs:
        lines.append("\n### 📚 Documentation Needs\n")
        for file, coverage in low_docs:
            lines.append(f"- `{file}`: {coverage*100:.0f}% documentation coverage")
        lines.append("\nPlease improve documentation coverage above 80%\n")
    
    # Test Coverage
    missing_tests = [f for f, data in results.items() 
                    if data['test_coverage'] is None 
                    or data['test_coverage'] < 0.6]
    
    if missing_tests:
        lines.append("\n### 🧪 Test Coverage\n")
        lines.append("The following files need better test coverage:\n")
        for file in missing_tests:
            lines.append(f"- `{file}`")
    
    # Review Requirements
    all_reviews = set()
    for data in results.values():
        all_reviews.update(data['review_requirements'])
    
    if all_reviews:
        lines.append("\n### 👥 Review Requirements\n")
        for req in sorted(all_reviews):
            lines.append(f"- {req}")
    
    return "\n".join(lines)

def get_suggested_labels(results: Dict) -> Set[str]:
    """Aggregate all suggested labels from results."""
    labels = set()
    for data in results.values():
        labels.update(data['suggested_labels'])
    return labels

def get_required_reviewers(results: Dict) -> List[str]:
    """Determine required reviewers based on analysis."""
    reviewers = set()
    
    # Map review requirements to GitHub usernames
    review_map = {
        "Security team review required": ["security-team-lead"],
        "AI patterns review recommended": ["ai-review-team"],
    }
    
    for data in results.values():
        for req in data['review_requirements']:
            if req in review_map:
                reviewers.update(review_map[req])
    
    return sorted(reviewers)

def update_pr(pr: PullRequest, results: Dict) -> None:
    """Update PR with analysis results."""
    # Post comment
    comment = format_analysis_comment(results)
    pr.create_issue_comment(comment)
    
    # Add labels
    labels = get_suggested_labels(results)
    for label in labels:
        pr.add_to_labels(label)
    
    # Request reviews
    reviewers = get_required_reviewers(results)
    if reviewers:
        pr.create_review_request(reviewers=reviewers)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--results', required=True,
                       help='JSON file with analysis results')
    parser.add_argument('--pr', type=int, required=True,
                       help='PR number to update')
    args = parser.parse_args()
    
    # Load results
    with open(args.results) as f:
        results = json.load(f)
    
    # Connect to GitHub
    token = os.environ['GITHUB_TOKEN']
    repo = os.environ['GITHUB_REPOSITORY']
    gh = Github(token)
    repo = gh.get_repo(repo)
    pr = repo.get_pull(args.pr)
    
    # Update PR
    update_pr(pr, results)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())