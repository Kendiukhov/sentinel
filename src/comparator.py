"""
Comparator for AI Safety Plans

Generates cross-lab comparisons and identifies patterns across evaluations.
"""

import json
from pathlib import Path
from dataclasses import dataclass
from typing import Optional

from analyzer import FrameworkLoader


@dataclass
class ComparisonResult:
    """Result of comparing labs on a dimension or overall."""
    dimension_id: str
    rankings: list[dict]  # [{lab_id, lab_name, score, rank}]
    best_practices: list[str]
    common_gaps: list[str]
    notable_differences: list[str]


class Comparator:
    """Compare multiple lab evaluations."""
    
    def __init__(
        self, 
        evaluations_dir: str = "data/evaluations",
        framework_dir: str = "framework"
    ):
        self.evaluations_dir = Path(evaluations_dir)
        self.framework = FrameworkLoader(framework_dir)
        self.evaluations = self._load_evaluations()
    
    def _load_evaluations(self) -> dict:
        """Load all evaluation files."""
        evaluations = {}
        
        if not self.evaluations_dir.exists():
            return evaluations
        
        for eval_file in self.evaluations_dir.glob("*.json"):
            with open(eval_file, "r") as f:
                data = json.load(f)
                evaluations[data["lab_id"]] = data
        
        return evaluations
    
    def compare_dimension(self, dimension_id: str) -> ComparisonResult:
        """Compare all labs on a specific dimension."""
        dimension = self.framework.get_dimension(dimension_id)
        if not dimension:
            raise ValueError(f"Unknown dimension: {dimension_id}")
        
        # Collect scores
        scores = []
        all_evidence = []
        all_gaps = []
        
        for lab_id, eval_data in self.evaluations.items():
            dim_data = eval_data.get("dimensions", {}).get(dimension_id, {})
            scores.append({
                "lab_id": lab_id,
                "lab_name": eval_data.get("lab_name", lab_id),
                "score": dim_data.get("score", 0),
                "evidence": dim_data.get("evidence", []),
                "gaps": dim_data.get("gaps", []),
                "green_flags": dim_data.get("green_flags", [])
            })
            all_evidence.extend(dim_data.get("evidence", []))
            all_gaps.extend(dim_data.get("gaps", []))
        
        # Sort by score
        scores.sort(key=lambda x: x["score"], reverse=True)
        
        # Assign ranks
        for i, s in enumerate(scores):
            s["rank"] = i + 1
        
        # Identify best practices (from top performers)
        best_practices = []
        for s in scores[:3]:  # Top 3
            if s["score"] >= 2:
                best_practices.extend(s.get("green_flags", []))
        
        # Identify common gaps
        gap_counts = {}
        for gap in all_gaps:
            gap_counts[gap] = gap_counts.get(gap, 0) + 1
        common_gaps = [
            gap for gap, count in gap_counts.items() 
            if count >= len(self.evaluations) // 2
        ]
        
        # Notable differences
        score_range = (
            scores[-1]["score"] if scores else 0,
            scores[0]["score"] if scores else 0
        )
        notable = []
        if score_range[1] - score_range[0] >= 2:
            notable.append(
                f"Large spread: scores range from {score_range[0]} to {score_range[1]}"
            )
        
        return ComparisonResult(
            dimension_id=dimension_id,
            rankings=[
                {
                    "lab_id": s["lab_id"],
                    "lab_name": s["lab_name"],
                    "score": s["score"],
                    "rank": s["rank"]
                }
                for s in scores
            ],
            best_practices=list(set(best_practices)),
            common_gaps=common_gaps,
            notable_differences=notable
        )
    
    def compare_category(self, category: str) -> dict:
        """Compare all labs on a category."""
        scores = []
        
        for lab_id, eval_data in self.evaluations.items():
            cat_score = eval_data.get("category_scores", {}).get(category, 0)
            scores.append({
                "lab_id": lab_id,
                "lab_name": eval_data.get("lab_name", lab_id),
                "score": cat_score
            })
        
        scores.sort(key=lambda x: x["score"], reverse=True)
        
        for i, s in enumerate(scores):
            s["rank"] = i + 1
        
        return {
            "category": category,
            "rankings": scores
        }
    
    def compare_overall(self) -> dict:
        """Compare overall scores across all labs."""
        scores = []
        
        for lab_id, eval_data in self.evaluations.items():
            scores.append({
                "lab_id": lab_id,
                "lab_name": eval_data.get("lab_name", lab_id),
                "overall_score": eval_data.get("overall_score", 0),
                "category_scores": eval_data.get("category_scores", {})
            })
        
        scores.sort(key=lambda x: x["overall_score"], reverse=True)
        
        for i, s in enumerate(scores):
            s["rank"] = i + 1
        
        return {
            "rankings": scores,
            "average_score": sum(s["overall_score"] for s in scores) / len(scores) if scores else 0
        }
    
    def generate_comparison_matrix(self) -> dict:
        """Generate a full comparison matrix for all dimensions and labs."""
        matrix = {
            "labs": list(self.evaluations.keys()),
            "dimensions": {},
            "categories": {},
            "overall": {}
        }
        
        # Dimension scores
        for dim in self.framework.get_all_dimensions():
            dim_id = dim["id"]
            matrix["dimensions"][dim_id] = {
                "name": dim["name"],
                "category": dim["category"],
                "scores": {}
            }
            for lab_id, eval_data in self.evaluations.items():
                dim_data = eval_data.get("dimensions", {}).get(dim_id, {})
                matrix["dimensions"][dim_id]["scores"][lab_id] = dim_data.get("score", None)
        
        # Category scores
        for cat in self.framework.get_categories():
            cat_id = cat["id"]
            matrix["categories"][cat_id] = {
                "name": cat["name"],
                "scores": {}
            }
            for lab_id, eval_data in self.evaluations.items():
                matrix["categories"][cat_id]["scores"][lab_id] = \
                    eval_data.get("category_scores", {}).get(cat_id, None)
        
        # Overall scores
        for lab_id, eval_data in self.evaluations.items():
            matrix["overall"][lab_id] = eval_data.get("overall_score", None)
        
        return matrix
    
    def save_comparison(self, output_path: str = "data/comparison.json"):
        """Save the full comparison to a JSON file."""
        comparison = {
            "matrix": self.generate_comparison_matrix(),
            "overall": self.compare_overall(),
            "categories": {
                cat["id"]: self.compare_category(cat["id"])
                for cat in self.framework.get_categories()
            }
        }
        
        with open(output_path, "w") as f:
            json.dump(comparison, f, indent=2)
        
        return output_path


if __name__ == "__main__":
    comparator = Comparator()
    
    if comparator.evaluations:
        print("Loaded evaluations:", list(comparator.evaluations.keys()))
        comparison = comparator.compare_overall()
        print("\nOverall rankings:")
        for r in comparison["rankings"]:
            print(f"  {r['rank']}. {r['lab_name']}: {r['overall_score']:.2f}")
    else:
        print("No evaluations found. Run analyzer first to create evaluations.")
