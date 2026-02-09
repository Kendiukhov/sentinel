"""
Tests for Analyzer Module
"""

import pytest
from pathlib import Path

from analyzer import Analyzer, FrameworkLoader, DimensionScore, LabEvaluation


class TestDimensionScore:
    """Tests for DimensionScore dataclass."""
    
    def test_dimension_score_creation(self):
        """Test creating a DimensionScore."""
        score = DimensionScore(
            dimension_id="test_dim",
            score=3,
            confidence="high",
            evidence=["Evidence 1"],
            green_flags=["Good practice"],
            gaps=[]
        )
        
        assert score.dimension_id == "test_dim"
        assert score.score == 3
        assert score.confidence == "high"
        assert len(score.evidence) == 1


class TestLabEvaluation:
    """Tests for LabEvaluation dataclass."""
    
    def test_lab_evaluation_to_dict(self):
        """Test LabEvaluation serialization."""
        evaluation = LabEvaluation(
            lab_id="test_lab",
            lab_name="Test Lab",
            evaluation_date="2026-02-09",
            overall_score=2.5,
            category_scores={"cat1": 2.5},
            sources=["doc1.md"]
        )
        
        data = evaluation.to_dict()
        
        assert isinstance(data, dict)
        assert data["lab_id"] == "test_lab"
        assert data["overall_score"] == 2.5


class TestFrameworkLoader:
    """Tests for FrameworkLoader class."""
    
    def test_load_dimensions(self, sample_framework: Path):
        """Test loading framework dimensions."""
        framework = FrameworkLoader(str(sample_framework))
        dimensions = framework.get_all_dimensions()
        
        assert len(dimensions) == 2
        assert dimensions[0]["id"] == "test_dim_1"
    
    def test_get_dimension(self, sample_framework: Path):
        """Test getting a specific dimension."""
        framework = FrameworkLoader(str(sample_framework))
        dim = framework.get_dimension("test_dim_1")
        
        assert dim is not None
        assert dim["name"] == "Test Dimension 1"
    
    def test_get_nonexistent_dimension(self, sample_framework: Path):
        """Test getting a non-existent dimension."""
        framework = FrameworkLoader(str(sample_framework))
        dim = framework.get_dimension("nonexistent")
        
        assert dim is None
    
    def test_get_categories(self, sample_framework: Path):
        """Test loading categories."""
        framework = FrameworkLoader(str(sample_framework))
        categories = framework.get_categories()
        
        assert len(categories) >= 1
        assert any(c["id"] == "test_category" for c in categories)
    
    def test_get_dimensions_by_category(self, sample_framework: Path):
        """Test filtering dimensions by category."""
        framework = FrameworkLoader(str(sample_framework))
        dims = framework.get_dimensions_by_category("test_category")
        
        assert len(dims) == 2
        assert all(d["category"] == "test_category" for d in dims)


class TestAnalyzer:
    """Tests for Analyzer class."""
    
    def test_analyze_dimension_without_llm(self, sample_framework: Path):
        """Test analyzing a dimension without LLM."""
        analyzer = Analyzer(str(sample_framework))
        
        documents = ["This is a test document about alignment."]
        score = analyzer.analyze_dimension("test_dim_1", documents, llm_client=None)
        
        # Without LLM, should return placeholder
        assert isinstance(score, DimensionScore)
        assert score.dimension_id == "test_dim_1"
    
    def test_calculate_category_score(self, sample_framework: Path):
        """Test calculating category scores."""
        analyzer = Analyzer(str(sample_framework))
        
        scores = {
            "test_dim_1": DimensionScore(
                dimension_id="test_dim_1",
                score=3,
                confidence="high"
            ),
            "test_dim_2": DimensionScore(
                dimension_id="test_dim_2",
                score=2,
                confidence="medium"
            )
        }
        
        cat_score = analyzer.calculate_category_score(scores, "test_category")
        
        assert cat_score == 2.5  # Average of 3 and 2
    
    def test_calculate_overall_score(self, sample_framework: Path):
        """Test calculating overall score."""
        analyzer = Analyzer(str(sample_framework))
        
        category_scores = {
            "cat1": 3.0,
            "cat2": 2.0
        }
        
        overall = analyzer.calculate_overall_score(category_scores)
        
        assert overall > 0  # Just check it's calculated
    
    def test_create_evaluation(self, sample_framework: Path):
        """Test creating a full evaluation."""
        analyzer = Analyzer(str(sample_framework))
        
        dimension_scores = {
            "test_dim_1": DimensionScore(
                dimension_id="test_dim_1",
                score=3,
                confidence="high"
            ),
            "test_dim_2": DimensionScore(
                dimension_id="test_dim_2",
                score=2,
                confidence="medium"
            )
        }
        
        evaluation = analyzer.create_evaluation(
            lab_id="test_lab",
            lab_name="Test Lab",
            dimension_scores=dimension_scores,
            sources=["doc1.md"]
        )
        
        assert evaluation.lab_id == "test_lab"
        assert evaluation.overall_score > 0


class TestRealFramework:
    """Tests against real project framework."""
    
    def test_load_real_framework(self, real_config):
        """Test loading real framework."""
        framework = FrameworkLoader(str(real_config.paths.framework_dir))
        dimensions = framework.get_all_dimensions()
        
        # Should have 21 dimensions
        assert len(dimensions) == 21
    
    def test_real_categories(self, real_config):
        """Test loading real categories."""
        framework = FrameworkLoader(str(real_config.paths.framework_dir))
        categories = framework.get_categories()
        
        # Should have 3 categories
        assert len(categories) == 3
    
    def test_real_critical_dimensions(self, real_config):
        """Test that critical dimensions exist."""
        framework = FrameworkLoader(str(real_config.paths.framework_dir))
        
        critical_ids = [
            "deceptive_alignment",
            "inner_alignment",
            "first_critical_try",
            "sharp_left_turn"
        ]
        
        for dim_id in critical_ids:
            dim = framework.get_dimension(dim_id)
            assert dim is not None, f"Critical dimension {dim_id} not found"
