#!/usr/bin/env python3
"""
Enhanced Error Learning and Knowledge Base System

Source: dev-refactor/scripts/error_learner.py
Confidence: 90%
Extracted: 2025-10-16

Features:
- Automatic error capture and categorization
- Solution effectiveness tracking
- Pattern recognition
- Frequency analysis
"""

import json
import os
import hashlib
from datetime import datetime
from pathlib import Path


class ErrorLearner:
    """
    Error learning system that captures errors, tracks solutions,
    and learns patterns over time.
    """
    
    def __init__(self, kb_dir=None):
        """Initialize error learner with knowledge base directory."""
        self.kb_dir = Path(kb_dir) if kb_dir else Path("knowledge_base")
        self.kb_dir.mkdir(exist_ok=True)
        self.errors_file = self.kb_dir / "errors.json"
        self.solutions_file = self.kb_dir / "solutions.json"
        self.patterns_file = self.kb_dir / "patterns.json"
    
    def capture_error(self, error_msg, context="", script_name="unknown"):
        """
        Capture and categorize errors for learning.
        
        Args:
            error_msg: Error message to capture
            context: Context where error occurred
            script_name: Name of script that generated error
            
        Returns:
            Error ID (hash)
        """
        error_hash = hashlib.md5(error_msg.encode(), usedforsecurity=False).hexdigest()[:8]
        
        error_entry = {
            "id": error_hash,
            "message": error_msg,
            "context": context,
            "script": script_name,
            "timestamp": datetime.now().isoformat(),
            "frequency": 1,
            "category": self._categorize_error(error_msg)
        }
        
        errors = self._load_json(self.errors_file)
        
        if error_hash in errors:
            errors[error_hash]["frequency"] += 1
            errors[error_hash]["last_seen"] = datetime.now().isoformat()
        else:
            errors[error_hash] = error_entry
        
        self._save_json(self.errors_file, errors)
        return error_hash
    
    def add_solution(self, error_id, solution, effectiveness=1.0):
        """
        Add solution for specific error.
        
        Args:
            error_id: Error ID to add solution for
            solution: Solution description
            effectiveness: Effectiveness score (0.0 to 1.0)
        """
        solutions = self._load_json(self.solutions_file)
        
        if error_id not in solutions:
            solutions[error_id] = []
        
        solution_entry = {
            "solution": solution,
            "effectiveness": effectiveness,
            "added": datetime.now().isoformat(),
            "usage_count": 0
        }
        
        solutions[error_id].append(solution_entry)
        self._save_json(self.solutions_file, solutions)
    
    def get_solution(self, error_msg):
        """
        Get best solution for error.
        
        Args:
            error_msg: Error message to find solution for
            
        Returns:
            Best solution string or None
        """
        error_hash = hashlib.md5(error_msg.encode(), usedforsecurity=False).hexdigest()[:8]
        solutions = self._load_json(self.solutions_file)
        
        if error_hash in solutions:
            # Sort by effectiveness and usage
            best_solution = max(solutions[error_hash], 
                              key=lambda x: x["effectiveness"] * (1 + x["usage_count"]))
            best_solution["usage_count"] += 1
            self._save_json(self.solutions_file, solutions)
            return best_solution["solution"]
        
        return None
    
    def learn_pattern(self, pattern_type, pattern_data):
        """
        Learn recurring patterns.
        
        Args:
            pattern_type: Type of pattern
            pattern_data: Pattern data to store
        """
        patterns = self._load_json(self.patterns_file)
        
        if pattern_type not in patterns:
            patterns[pattern_type] = []
        
        patterns[pattern_type].append({
            "data": pattern_data,
            "learned": datetime.now().isoformat(),
            "confidence": 0.8
        })
        
        self._save_json(self.patterns_file, patterns)
    
    def _categorize_error(self, error_msg):
        """Categorize error by type."""
        error_lower = error_msg.lower()
        
        if "permission" in error_lower:
            return "permissions"
        elif "not found" in error_lower:
            return "missing_file"
        elif "syntax" in error_lower:
            return "syntax"
        elif "network" in error_lower or "timeout" in error_lower:
            return "network"
        else:
            return "general"
    
    def _load_json(self, file_path):
        """Load JSON file safely."""
        if file_path.exists():
            try:
                with open(file_path) as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def _save_json(self, file_path, data):
        """Save JSON file safely."""
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2)


def main():
    """CLI interface for error learner."""
    import sys
    
    learner = ErrorLearner()
    
    if len(sys.argv) >= 3:
        action = sys.argv[1]
        
        if action == "capture":
            error_msg = sys.argv[2]
            context = sys.argv[3] if len(sys.argv) > 3 else ""
            script = sys.argv[4] if len(sys.argv) > 4 else "unknown"
            error_id = learner.capture_error(error_msg, context, script)
            print(f"Error captured: {error_id}")
        
        elif action == "solve":
            error_msg = sys.argv[2]
            solution = learner.get_solution(error_msg)
            if solution:
                print(f"Suggested solution: {solution}")
            else:
                print("No solution found in knowledge base")
        
        elif action == "add_solution":
            error_id = sys.argv[2]
            solution = sys.argv[3]
            learner.add_solution(error_id, solution)
            print("Solution added to knowledge base")
    else:
        print("Usage:")
        print("  error_learner.py capture <error_msg> [context] [script]")
        print("  error_learner.py solve <error_msg>")
        print("  error_learner.py add_solution <error_id> <solution>")


if __name__ == "__main__":
    main()
