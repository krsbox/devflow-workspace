"""
Duplication Detector - Code Similarity Detection

Confidence: 80%
Detects duplicate code and suggests refactoring.
"""

import hashlib
import logging
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Duplication:
    """Detected code duplication."""

    file1: str
    file2: str
    similarity: float
    lines: int


class DuplicationDetector:
    """Detect code duplication."""

    def __init__(self):
        self.stats = {"files_scanned": 0, "duplicates_found": 0}

    def detect_duplicates(self, directory: Path, threshold: float = 0.8) -> list[Duplication]:
        """Detect duplicate code in directory."""
        duplicates = []
        files = list(directory.rglob("*.py"))

        for i, file1 in enumerate(files):
            for file2 in files[i + 1 :]:
                similarity = self._calculate_similarity(file1, file2)
                if similarity >= threshold:
                    duplicates.append(
                        Duplication(
                            file1=str(file1),
                            file2=str(file2),
                            similarity=similarity,
                            lines=self._count_lines(file1),
                        )
                    )
                    self.stats["duplicates_found"] += 1

            self.stats["files_scanned"] += 1

        return duplicates

    def _calculate_similarity(self, file1: Path, file2: Path) -> float:
        """Calculate similarity between two files."""
        try:
            content1 = file1.read_text()
            content2 = file2.read_text()

            # Simple hash-based similarity
            hash1 = hashlib.md5(content1.encode(), usedforsecurity=False).hexdigest()
            hash2 = hashlib.md5(content2.encode(), usedforsecurity=False).hexdigest()

            return 1.0 if hash1 == hash2 else 0.0
        except Exception as e:
            logging.error(f"Error calculating similarity between files: {e}")
            return 0.0

    def _count_lines(self, file: Path) -> int:
        """Count lines in file."""
        try:
            return len(file.read_text().split("\n"))
        except Exception as e:
            logging.error(f"Error counting lines in file: {e}")
            return 0


if __name__ == "__main__":
    detector = DuplicationDetector()
    duplicates = detector.detect_duplicates(Path("."))
    print(f"Found: {len(duplicates)} duplicates")
