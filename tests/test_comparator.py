"""
Tests for Comparator Module
"""

import pytest
from pathlib import Path
import json

from comparator import Comparator, ComparisonResult


class TestComparator:
    """Tests for Comparator class."""
    
    def test_load_evaluations(self, sample_framework: Path, sample_evaluations: Path):
        """Test loading evaluations."""
        comparator = Comparator(
            evaluations_dir=str(sample_evaluations),
            framework_dir=str(sample_framework)
        )
        
        assert len(comparator.evaluations) >= 1
        assert "test_lab" in comparator.evaluations
    
    def test_compare_dimension(self, sample_framework: Path, sample_evaluations: Path):
        """Test comparing labs on a dimension."""
        comparator = Comparator(
            evaluations_dir=str(sample_evaluations),
            framework_dir=str(sample_framework)
        )
        
        result = comparator.compare_dimension("test_dim_1")
        
        assert isinstance(result, ComparisonResult)
        assert result.dimension_id == "test_dim_1"
        assert len(result.rankings) >= 1
    
    def test_compare_overall(self, sample_framework: Path, sample_evaluations: Path):
        """Test overall comparison."""
        comparator = Comparator(
            evaluations_dir=str(sample_evaluations),
            framework_dir=str(sample_framework)
        )
        
        result = comparator.compare_overall()
        
        assert "rankings" in result
        assert "average_score" in result
        assert len(result["rankings"]) >= 1
    
    def test_generate_comparison_matrix(self, sample_framework: Path, sample_evaluations: Path):
        """Test generating comparison matrix."""
        comparator = Comparator(
            evaluations_dir=str(sample_evaluations),
            framework_dir=str(sample_framework)
        )
        
        matrix = comparator.generate_comparison_matrix()
        
        assert "labs" in matrix
        assert "dimensions" in matrix
        assert "overall" in matrix
    
    def test_save_comparison(self, sample_framework: Path, sample_evaluations: Path, temp_dir: Path):
        """Test saving comparison to file."""
        comparator = Comparator(
            evaluations_dir=str(sample_evaluations),
            framework_dir=str(sample_framework)
        )
        
        output_path = temp_dir / "comparison.json"
        comparator.save_comparison(str(output_path))
        
        assert output_path.exists()
        
        with open(output_path) as f:
            data = json.load(f)
        
        assert "matrix" in data
        assert "overall" in data


class TestComparisonResult:
    """Tests for ComparisonResult dataclass."""
    
    def test_comparison_result_creation(self):
        """Test creating a ComparisonResult."""
        result = ComparisonResult(
            dimension_id="test_dim",
            rankings=[{"lab_id": "lab1", "score": 3, "rank": 1}],
            best_practices=["Practice 1"],
            common_gaps=["Gap 1"],
            notable_differences=["Difference 1"]
        )
        
        assert result.dimension_id == "test_dim"
        assert len(result.rankings) == 1
        assert len(result.best_practices) == 1


class TestRealComparisons:
    """Tests against real project data."""
    
    def test_load_real_evaluations(self, real_config):
        """Test loading real evaluations."""
        comparator = Comparator(
            evaluations_dir=str(real_config.paths.evaluations_dir),
            framework_dir=str(real_config.paths.framework_dir)
        )
        
        # Should have evaluations for 6 labs
        assert len(comparator.evaluations) >= 6
    
    def test_real_overall_rankings(self, real_config):
        """Test real overall rankings."""
        comparator = Comparator(
            evaluations_dir=str(real_config.paths.evaluations_dir),
            framework_dir=str(real_config.paths.framework_dir)
        )
        
        result = comparator.compare_overall()
        
        # Anthropic should be ranked first
        rankings = result["rankings"]
        assert rankings[0]["lab_name"] == "Anthropic"
        assert rankings[0]["overall_score"] >= 3.0
    
    def test_real_dimension_comparison(self, real_config):
        """Test comparing real dimension scores."""
        comparator = Comparator(
            evaluations_dir=str(real_config.paths.evaluations_dir),
            framework_dir=str(real_config.paths.framework_dir)
        )
        
        # Test critical dimension
        result = comparator.compare_dimension("deceptive_alignment")
        
        assert len(result.rankings) >= 6
        # Check Anthropic is among top
        top_lab = result.rankings[0]
        assert top_lab["lab_id"] == "anthropic"
        # Score may vary based on data, just check it exists
        assert "score" in top_lab
    
    def test_real_matrix_generation(self, real_config):
        """Test generating real comparison matrix."""
        comparator = Comparator(
            evaluations_dir=str(real_config.paths.evaluations_dir),
            framework_dir=str(real_config.paths.framework_dir)
        )
        
        matrix = comparator.generate_comparison_matrix()
        
        # Should have all 21 dimensions
        assert len(matrix["dimensions"]) == 21
        
        # Should have 6 labs
        assert len(matrix["labs"]) >= 6
