"""
AI Safety Plans Comparison - Analysis Engine

This module provides the core analysis functionality for evaluating
AI lab safety plans against the Hard Problems of Alignment framework.
"""

import json
import os
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class DimensionScore:
    """Score for a single dimension of the framework."""
    dimension_id: str
    score: int  # 0-4
    confidence: str  # low, medium, high
    evidence: list[str] = field(default_factory=list)
    red_flags: list[str] = field(default_factory=list)
    green_flags: list[str] = field(default_factory=list)
    gaps: list[str] = field(default_factory=list)
    justification: str = ""


@dataclass 
class LabEvaluation:
    """Complete evaluation of a lab against the framework."""
    lab_id: str
    lab_name: str
    evaluation_date: str
    dimensions: dict[str, DimensionScore] = field(default_factory=dict)
    category_scores: dict[str, float] = field(default_factory=dict)
    overall_score: float = 0.0
    sources: list[str] = field(default_factory=list)
    
    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "lab_id": self.lab_id,
            "lab_name": self.lab_name,
            "evaluation_date": self.evaluation_date,
            "dimensions": {
                dim_id: {
                    "score": dim.score,
                    "confidence": dim.confidence,
                    "evidence": dim.evidence,
                    "red_flags": dim.red_flags,
                    "green_flags": dim.green_flags,
                    "gaps": dim.gaps,
                    "justification": dim.justification
                }
                for dim_id, dim in self.dimensions.items()
            },
            "category_scores": self.category_scores,
            "overall_score": self.overall_score,
            "sources": self.sources
        }


class FrameworkLoader:
    """Load and manage the evaluation framework."""
    
    def __init__(self, framework_dir: str = "framework"):
        self.framework_dir = Path(framework_dir)
        self.dimensions = self._load_dimensions()
        self.rubrics = self._load_rubrics()
    
    def _load_dimensions(self) -> dict:
        """Load dimensions from JSON file."""
        with open(self.framework_dir / "dimensions.json", "r") as f:
            return json.load(f)
    
    def _load_rubrics(self) -> dict:
        """Load rubrics from JSON file."""
        with open(self.framework_dir / "rubrics.json", "r") as f:
            return json.load(f)
    
    def get_dimension(self, dimension_id: str) -> Optional[dict]:
        """Get a specific dimension by ID."""
        for dim in self.dimensions["dimensions"]:
            if dim["id"] == dimension_id:
                return dim
        return None
    
    def get_dimensions_by_category(self, category: str) -> list[dict]:
        """Get all dimensions in a category."""
        return [
            dim for dim in self.dimensions["dimensions"]
            if dim["category"] == category
        ]
    
    def get_all_dimensions(self) -> list[dict]:
        """Get all dimensions."""
        return self.dimensions["dimensions"]
    
    def get_categories(self) -> list[dict]:
        """Get all categories."""
        return self.dimensions["categories"]


class Analyzer:
    """
    Main analysis engine for evaluating AI lab safety plans.
    
    This class coordinates the analysis of safety documentation
    against the framework dimensions.
    """
    
    def __init__(self, framework_dir: str = "framework"):
        self.framework = FrameworkLoader(framework_dir)
        self.critical_dimensions = self.framework.rubrics.get(
            "aggregation_rules", {}
        ).get("critical_dimensions", [])
    
    def analyze_dimension(
        self, 
        dimension_id: str, 
        documents: list[str],
        llm_client = None
    ) -> DimensionScore:
        """
        Analyze documents against a single dimension.
        
        Args:
            dimension_id: ID of the dimension to evaluate
            documents: List of document texts to analyze
            llm_client: Optional LLM client for AI-assisted analysis
            
        Returns:
            DimensionScore with the evaluation results
        """
        dimension = self.framework.get_dimension(dimension_id)
        if not dimension:
            raise ValueError(f"Unknown dimension: {dimension_id}")
        
        # If LLM client provided, use AI-assisted analysis
        if llm_client:
            return self._analyze_with_llm(dimension, documents, llm_client)
        
        # Otherwise return a placeholder for manual analysis
        return DimensionScore(
            dimension_id=dimension_id,
            score=0,
            confidence="low",
            justification="Manual analysis required - no LLM client provided"
        )
    
    def _analyze_with_llm(
        self, 
        dimension: dict, 
        documents: list[str],
        llm_client
    ) -> DimensionScore:
        """Use LLM to analyze documents against a dimension."""
        # Build the analysis prompt
        prompt_template = self.framework.rubrics["analysis_prompts"]["general"]
        
        key_questions = "\n".join(
            f"- {q}" for q in dimension["key_questions"]
        )
        
        prompt = prompt_template.format(
            dimension_name=dimension["name"],
            core_problem=dimension["core_problem"],
            key_questions=key_questions
        )
        
        # Combine documents
        combined_docs = "\n\n---\n\n".join(documents)
        
        full_prompt = f"{prompt}\n\nDocumentation to analyze:\n\n{combined_docs}"
        
        # Call LLM (implementation depends on client type)
        # This is a placeholder - actual implementation would call the LLM API
        response = llm_client.analyze(full_prompt)
        
        # Parse response into DimensionScore
        return self._parse_llm_response(dimension["id"], response)
    
    def _parse_llm_response(self, dimension_id: str, response: dict) -> DimensionScore:
        """Parse LLM response into a DimensionScore."""
        return DimensionScore(
            dimension_id=dimension_id,
            score=response.get("score", 0),
            confidence=response.get("confidence", "low"),
            evidence=response.get("evidence", []),
            red_flags=response.get("red_flags", []),
            green_flags=response.get("green_flags", []),
            gaps=response.get("gaps", []),
            justification=response.get("justification", "")
        )
    
    def calculate_category_score(
        self, 
        dimension_scores: dict[str, DimensionScore],
        category: str
    ) -> float:
        """Calculate aggregate score for a category."""
        category_dims = self.framework.get_dimensions_by_category(category)
        
        if not category_dims:
            return 0.0
        
        total_weight = 0.0
        weighted_sum = 0.0
        
        for dim in category_dims:
            dim_id = dim["id"]
            if dim_id not in dimension_scores:
                continue
                
            weight = 1.5 if dim_id in self.critical_dimensions else 1.0
            weighted_sum += dimension_scores[dim_id].score * weight
            total_weight += weight
        
        if total_weight == 0:
            return 0.0
            
        return weighted_sum / total_weight
    
    def calculate_overall_score(self, category_scores: dict[str, float]) -> float:
        """Calculate overall score from category scores."""
        weights = {
            "technical": 0.50,
            "organizational": 0.30,
            "capability": 0.20
        }
        
        total = 0.0
        for category, weight in weights.items():
            total += category_scores.get(category, 0.0) * weight
        
        return total
    
    def create_evaluation(
        self,
        lab_id: str,
        lab_name: str,
        dimension_scores: dict[str, DimensionScore],
        sources: list[str]
    ) -> LabEvaluation:
        """Create a complete lab evaluation from dimension scores."""
        # Calculate category scores
        category_scores = {}
        for category in self.framework.get_categories():
            cat_id = category["id"]
            category_scores[cat_id] = self.calculate_category_score(
                dimension_scores, cat_id
            )
        
        # Calculate overall score
        overall_score = self.calculate_overall_score(category_scores)
        
        return LabEvaluation(
            lab_id=lab_id,
            lab_name=lab_name,
            evaluation_date=datetime.now().isoformat(),
            dimensions=dimension_scores,
            category_scores=category_scores,
            overall_score=overall_score,
            sources=sources
        )
    
    def save_evaluation(self, evaluation: LabEvaluation, output_dir: str = "data/evaluations"):
        """Save evaluation to JSON file."""
        output_path = Path(output_dir) / f"{evaluation.lab_id}.json"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, "w") as f:
            json.dump(evaluation.to_dict(), f, indent=2)
        
        return output_path


def main():
    """Example usage of the analyzer."""
    # Initialize analyzer
    analyzer = Analyzer()
    
    # Print framework summary
    print("Hard Problems of Alignment Framework")
    print("=" * 50)
    
    for category in analyzer.framework.get_categories():
        dims = analyzer.framework.get_dimensions_by_category(category["id"])
        print(f"\n{category['name']} ({len(dims)} dimensions):")
        for dim in dims:
            critical = " [CRITICAL]" if dim["id"] in analyzer.critical_dimensions else ""
            print(f"  - {dim['name']}{critical}")
    
    print(f"\nTotal dimensions: {len(analyzer.framework.get_all_dimensions())}")


if __name__ == "__main__":
    main()
