#!/usr/bin/env python3
"""
AI Contribution Analyzer for DevFlow workspace.

This tool provides static analysis and validation specifically for AI-generated code:
1. Detects likely AI-generated code patterns
2. Validates documentation completeness
3. Checks for security patterns
4. Ensures test coverage requirements
5. Generates PR documentation

Usage:
    ai_analyzer.py --files file1.py file2.py
    ai_analyzer.py --pr <pr_number>
"""
import argparse
import ast
import json
import os
import re
from dataclasses import dataclass
from typing import Dict, List, Optional, Set, Tuple

@dataclass
class AnalysisResult:
    """Represents the analysis results for a file or PR."""
    ai_confidence: float  # 0-1 score of AI generation likelihood
    doc_coverage: float  # 0-1 score of documentation completeness
    security_issues: List[str]  # Potential security concerns
    test_coverage: Optional[float]  # Test coverage percentage if available
    suggested_labels: Set[str]  # PR labels to apply
    review_requirements: List[str]  # Special review requirements

class AIPatternDetector:
    """Analyzes code for common AI-generated patterns."""
    
    def __init__(self):
        # Load known patterns
        self.patterns = {
            'docstring_template': r'"""[^"]*\b(param|return|raises)\b[^"]*"""',
            'code_block_markers': r'(# ?(?:begin|end|region|endregion).*)|(<\/?code>)',
            'explained_logic': r'# This .*(because|since|as|to handle).*',
            'comprehensive_error': r'except \w+( as \w+)?:.*\b(log|print|raise)\b'
        }
    
    def analyze_file(self, content: str) -> Tuple[float, List[str]]:
        """Analyze file content for AI patterns."""
        confidence = 0.0
        evidence = []
        
        # Check each pattern
        for name, pattern in self.patterns.items():
            matches = len(re.findall(pattern, content, re.MULTILINE))
            if matches > 0:
                confidence += 0.2 * min(matches, 5)  # Cap at 1.0
                evidence.append(f"Found {matches} instances of {name}")
        
        return min(confidence, 1.0), evidence

class DocumentationAnalyzer:
    """Analyzes documentation completeness."""
    
    def check_docstring_coverage(self, content: str) -> float:
        """Calculate documentation coverage score."""
        try:
            module = ast.parse(content)
            total_nodes = 0
            documented_nodes = 0
            
            for node in ast.walk(module):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)):
                    total_nodes += 1
                    if ast.get_docstring(node):
                        documented_nodes += 1
            
            return documented_nodes / total_nodes if total_nodes > 0 else 1.0
        except Exception as e:
            print(f"Warning: Doc analysis error: {e}")
            return 0.0

class SecurityScanner:
    """Scans for security-sensitive patterns."""
    
    def __init__(self):
        self.patterns = {
            'sql_injection': r'\b(execute|executemany)\s*\([^)]*\%|SELECT.*\+\s*\w+',
            'command_injection': r'\b(os\.system|subprocess\.run|eval|exec)\s*\([^)]*\w+\s*\)',
            'unsafe_deserialization': r'\b(pickle\.loads|yaml\.load|eval)\s*\(',
            'hardcoded_secrets': r'\b(password|secret|key|token)\s*=\s*["\'][^"\']+["\']'
        }
    
    def scan_content(self, content: str) -> List[str]:
        """Scan content for security issues."""
        issues = []
        for name, pattern in self.patterns.items():
            if re.search(pattern, content, re.IGNORECASE | re.MULTILINE):
                issues.append(f"Potential {name} risk detected")
        return issues

class TestCoverageValidator:
    """Validates test coverage requirements."""
    
    def check_test_coverage(self, file_path: str) -> Optional[float]:
        """Check test coverage for a file."""
        try:
            # Try to find corresponding test file
            test_file = self._find_test_file(file_path)
            if not test_file:
                return None
                
            # Count test functions
            with open(test_file, 'r') as f:
                content = f.read()
            
            test_count = len(re.findall(r'\bdef\s+test_\w+', content))
            return min(1.0, test_count / 5)  # Assume 5 tests is full coverage
            
        except Exception as e:
            print(f"Warning: Coverage check error: {e}")
            return None
    
    def _find_test_file(self, file_path: str) -> Optional[str]:
        """Find corresponding test file."""
        dir_name = os.path.dirname(file_path)
        base_name = os.path.basename(file_path)
        name, ext = os.path.splitext(base_name)
        
        test_paths = [
            os.path.join(dir_name, f'test_{base_name}'),
            os.path.join(dir_name, 'tests', f'test_{base_name}'),
            os.path.join(dir_name, '..', 'tests', f'test_{base_name}')
        ]
        
        for path in test_paths:
            if os.path.exists(path):
                return path
        return None

def analyze_files(files: List[str]) -> Dict[str, AnalysisResult]:
    """Analyze a list of files and return results."""
    results = {}
    
    pattern_detector = AIPatternDetector()
    doc_analyzer = DocumentationAnalyzer()
    security_scanner = SecurityScanner()
    coverage_validator = TestCoverageValidator()
    
    for file_path in files:
        try:
            with open(file_path, 'r') as f:
                content = f.read()
            
            # Run all analyzers
            ai_confidence, evidence = pattern_detector.analyze_file(content)
            doc_coverage = doc_analyzer.check_docstring_coverage(content)
            security_issues = security_scanner.scan_content(content)
            test_coverage = coverage_validator.check_test_coverage(file_path)
            
            # Determine required labels and reviews
            labels = {'copilot-assisted'} if ai_confidence > 0.5 else set()
            if security_issues:
                labels.add('security-review-required')
            if doc_coverage < 0.8:
                labels.add('needs-docs')
            
            # Determine review requirements
            reviews = []
            if security_issues:
                reviews.append("Security team review required")
            if ai_confidence > 0.7:
                reviews.append("AI patterns review recommended")
            
            results[file_path] = AnalysisResult(
                ai_confidence=ai_confidence,
                doc_coverage=doc_coverage,
                security_issues=security_issues,
                test_coverage=test_coverage,
                suggested_labels=labels,
                review_requirements=reviews
            )
            
        except Exception as e:
            print(f"Error analyzing {file_path}: {e}")
    
    return results

def main():
    parser = argparse.ArgumentParser(description="AI Contribution Analyzer")
    parser.add_argument('--files', nargs='+', help='Files to analyze')
    parser.add_argument('--pr', type=int, help='PR number to analyze')
    parser.add_argument('--output', default='analysis_report.json', 
                       help='Output file for results')
    args = parser.parse_args()
    
    if not (args.files or args.pr):
        parser.error("Either --files or --pr must be specified")
    
    # Analyze files
    files = args.files or []  # TODO: Get files from PR when --pr specified
    results = analyze_files(files)
    
    # Save results
    with open(args.output, 'w') as f:
        json.dump({
            k: {
                'ai_confidence': v.ai_confidence,
                'doc_coverage': v.doc_coverage,
                'security_issues': v.security_issues,
                'test_coverage': v.test_coverage,
                'suggested_labels': list(v.suggested_labels),
                'review_requirements': v.review_requirements
            } for k, v in results.items()
        }, f, indent=2)
    
    print(f"Analysis complete. Results saved to {args.output}")
    return 0

if __name__ == '__main__':
    raise SystemExit(main())