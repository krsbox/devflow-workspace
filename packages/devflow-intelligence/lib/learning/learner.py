"""
Learning System - Reusable Pattern

Confidence: 90% (Gold Tier)
Sources: dev-refactor (error learning, effectiveness tracking)

A reusable learning system pattern for components that improve over time.
This pattern is extracted and generalized for use across all components.

Pattern: Observe → Learn → Predict → Improve
"""

from typing import Any, Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime
from collections import defaultdict
import json
from pathlib import Path


@dataclass
class Observation:
    """Represents a single observation for learning."""
    input_data: Dict[str, Any]
    output_data: Dict[str, Any]
    success: bool
    timestamp: str
    context: Optional[Dict[str, Any]] = None
    metadata: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


@dataclass
class Prediction:
    """Represents a prediction with confidence."""
    output: Any
    confidence: float
    reasoning: Optional[str] = None
    alternatives: Optional[List[Tuple[Any, float]]] = None


class Learner:
    """
    Base class for learning systems that improve over time.
    
    Usage:
        learner = Learner(name="MyLearner")
        
        # Observe outcomes
        learner.observe(input_data, output_data, success=True)
        
        # Make predictions
        prediction = learner.predict(new_input)
        
        # Get insights
        insights = learner.get_insights()
    
    Confidence: 90% (extracted from dev-refactor)
    """

    def __init__(
        self,
        name: str,
        storage_path: Optional[Path] = None,
        auto_save: bool = True
    ):
        """
        Initialize learner.
        
        Args:
            name: Name of the learner
            storage_path: Path to store learning data
            auto_save: Whether to auto-save after observations
        """
        self.name = name
        self.storage_path = storage_path or Path(f"data/learning/{name}_history.json")
        self.auto_save = auto_save
        
        self.observations: List[Observation] = []
        self.patterns: Dict[str, Any] = {}
        self.success_rate: float = 0.0
        self.total_observations: int = 0
        self.successful_observations: int = 0
        
        # Load existing data if available
        if self.storage_path.exists():
            self.load()

    def observe(
        self,
        input_data: Dict[str, Any],
        output_data: Dict[str, Any],
        success: bool,
        context: Optional[Dict[str, Any]] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> None:
        """
        Record an observation for learning.
        
        Args:
            input_data: Input that was provided
            output_data: Output that was produced
            success: Whether the outcome was successful
            context: Optional context information
            metadata: Optional metadata
        """
        observation = Observation(
            input_data=input_data,
            output_data=output_data,
            success=success,
            timestamp=datetime.now().isoformat(),
            context=context,
            metadata=metadata
        )
        
        self.observations.append(observation)
        self.total_observations += 1
        if success:
            self.successful_observations += 1
        
        # Update success rate
        self.success_rate = self.successful_observations / self.total_observations
        
        # Learn from observation
        self._learn_from_observation(observation)
        
        # Auto-save if enabled
        if self.auto_save:
            self.save()

    def predict(
        self,
        input_data: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> Prediction:
        """
        Make a prediction based on learned patterns.
        
        Args:
            input_data: Input to make prediction for
            context: Optional context information
            
        Returns:
            Prediction with confidence score
        """
        # Find similar past observations
        similar_obs = self._find_similar_observations(input_data, limit=5)
        
        if not similar_obs:
            # No similar observations, return low confidence prediction
            return Prediction(
                output=None,
                confidence=0.0,
                reasoning="No similar observations found"
            )
        
        # Calculate prediction based on successful similar observations
        successful_similar = [obs for obs in similar_obs if obs.success]
        
        if not successful_similar:
            return Prediction(
                output=None,
                confidence=0.0,
                reasoning="No successful similar observations found"
            )
        
        # Use most common successful output
        output_counts: Dict[str, int] = defaultdict(int)
        for obs in successful_similar:
            output_key = json.dumps(obs.output_data, sort_keys=True)
            output_counts[output_key] += 1
        
        most_common_output = max(output_counts.items(), key=lambda x: x[1])
        output = json.loads(most_common_output[0])
        
        # Calculate confidence based on success rate of similar observations
        confidence = len(successful_similar) / len(similar_obs)
        
        return Prediction(
            output=output,
            confidence=confidence,
            reasoning=f"Based on {len(similar_obs)} similar observations, "
                     f"{len(successful_similar)} successful"
        )

    def get_insights(self) -> Dict[str, Any]:
        """
        Get insights from learning history.
        
        Returns:
            Dictionary with insights and statistics
        """
        insights = {
            "name": self.name,
            "total_observations": self.total_observations,
            "successful_observations": self.successful_observations,
            "success_rate": self.success_rate,
            "patterns_learned": len(self.patterns),
            "recent_performance": self._calculate_recent_performance(),
            "common_failures": self._identify_common_failures(),
            "best_practices": self._identify_best_practices()
        }
        
        return insights

    def get_effectiveness(self, input_pattern: Dict[str, Any]) -> float:
        """
        Get effectiveness score for a specific input pattern.
        
        Args:
            input_pattern: Input pattern to check effectiveness for
            
        Returns:
            Effectiveness score (0.0 to 1.0)
        """
        similar_obs = self._find_similar_observations(input_pattern)
        
        if not similar_obs:
            return 0.0
        
        successful = sum(1 for obs in similar_obs if obs.success)
        return successful / len(similar_obs)

    def reset(self) -> None:
        """Reset all learning data."""
        self.observations = []
        self.patterns = {}
        self.success_rate = 0.0
        self.total_observations = 0
        self.successful_observations = 0
        
        if self.auto_save:
            self.save()

    def save(self) -> None:
        """Save learning data to storage."""
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        
        data = {
            "name": self.name,
            "total_observations": self.total_observations,
            "successful_observations": self.successful_observations,
            "success_rate": self.success_rate,
            "patterns": self.patterns,
            "observations": [obs.to_dict() for obs in self.observations[-1000:]]  # Keep last 1000
        }
        
        with open(self.storage_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def load(self) -> None:
        """Load learning data from storage."""
        try:
            with open(self.storage_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.total_observations = data.get("total_observations", 0)
            self.successful_observations = data.get("successful_observations", 0)
            self.success_rate = data.get("success_rate", 0.0)
            self.patterns = data.get("patterns", {})
            
            # Reconstruct observations
            self.observations = [
                Observation(**obs_data)
                for obs_data in data.get("observations", [])
            ]
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Warning: Could not load learner data: {e}")

    # ==================== Private Methods ====================

    def _learn_from_observation(self, observation: Observation) -> None:
        """
        Learn patterns from an observation.
        
        Args:
            observation: Observation to learn from
        """
        # Extract patterns from successful observations
        if observation.success:
            # Create pattern key from input
            pattern_key = self._create_pattern_key(observation.input_data)
            
            if pattern_key not in self.patterns:
                self.patterns[pattern_key] = {
                    "count": 0,
                    "success_count": 0,
                    "effectiveness": 0.0,
                    "example_output": observation.output_data
                }
            
            self.patterns[pattern_key]["count"] += 1
            if observation.success:
                self.patterns[pattern_key]["success_count"] += 1
            
            # Update effectiveness
            pattern = self.patterns[pattern_key]
            pattern["effectiveness"] = pattern["success_count"] / pattern["count"]

    def _find_similar_observations(
        self,
        input_data: Dict[str, Any],
        limit: int = 10
    ) -> List[Observation]:
        """
        Find observations similar to the given input.
        
        Args:
            input_data: Input to find similar observations for
            limit: Maximum number of observations to return
            
        Returns:
            List of similar observations
        """
        # Simple similarity: match on common keys
        similar = []
        
        for obs in self.observations:
            similarity = self._calculate_similarity(input_data, obs.input_data)
            if similarity > 0.5:  # Threshold for similarity
                similar.append(obs)
        
        # Sort by most recent
        similar.sort(key=lambda x: x.timestamp, reverse=True)
        
        return similar[:limit]

    def _calculate_similarity(
        self,
        data1: Dict[str, Any],
        data2: Dict[str, Any]
    ) -> float:
        """
        Calculate similarity between two data dictionaries.
        
        Args:
            data1: First data dictionary
            data2: Second data dictionary
            
        Returns:
            Similarity score (0.0 to 1.0)
        """
        # Simple similarity: ratio of matching keys and values
        common_keys = set(data1.keys()) & set(data2.keys())
        
        if not common_keys:
            return 0.0
        
        matching = sum(1 for key in common_keys if data1[key] == data2[key])
        return matching / len(common_keys)

    def _create_pattern_key(self, input_data: Dict[str, Any]) -> str:
        """Create a pattern key from input data."""
        # Simple key: sorted JSON representation
        return json.dumps(input_data, sort_keys=True)

    def _calculate_recent_performance(self, window: int = 10) -> float:
        """Calculate success rate for recent observations."""
        recent = self.observations[-window:]
        if not recent:
            return 0.0
        
        successful = sum(1 for obs in recent if obs.success)
        return successful / len(recent)

    def _identify_common_failures(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Identify common failure patterns."""
        failures = [obs for obs in self.observations if not obs.success]
        
        # Group by input pattern
        failure_patterns: Dict[str, int] = defaultdict(int)
        for obs in failures:
            pattern_key = self._create_pattern_key(obs.input_data)
            failure_patterns[pattern_key] += 1
        
        # Sort by frequency
        common = sorted(
            failure_patterns.items(),
            key=lambda x: x[1],
            reverse=True
        )[:limit]
        
        return [
            {"pattern": json.loads(pattern), "count": count}
            for pattern, count in common
        ]

    def _identify_best_practices(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Identify best practices (most successful patterns)."""
        # Sort patterns by effectiveness
        best = sorted(
            self.patterns.items(),
            key=lambda x: (x[1]["effectiveness"], x[1]["count"]),
            reverse=True
        )[:limit]
        
        return [
            {
                "pattern": json.loads(pattern),
                "effectiveness": data["effectiveness"],
                "count": data["count"]
            }
            for pattern, data in best
        ]


# ==================== Example Usage ====================

if __name__ == "__main__":
    # Example: Learning system for code review
    learner = Learner(name="code_review", auto_save=False)
    
    # Observe some outcomes
    learner.observe(
        input_data={"file_type": "python", "has_tests": True},
        output_data={"quality_score": 95},
        success=True
    )
    
    learner.observe(
        input_data={"file_type": "python", "has_tests": False},
        output_data={"quality_score": 70},
        success=False
    )
    
    learner.observe(
        input_data={"file_type": "python", "has_tests": True},
        output_data={"quality_score": 92},
        success=True
    )
    
    # Make a prediction
    prediction = learner.predict(
        input_data={"file_type": "python", "has_tests": True}
    )
    
    print(f"Prediction: {prediction.output}")
    print(f"Confidence: {prediction.confidence}")
    print(f"Reasoning: {prediction.reasoning}")
    
    # Get insights
    insights = learner.get_insights()
    print(f"\nInsights:")
    print(f"  Success rate: {insights['success_rate']:.2%}")
    print(f"  Total observations: {insights['total_observations']}")
    print(f"  Patterns learned: {insights['patterns_learned']}")
