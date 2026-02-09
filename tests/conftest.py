"""
Test Configuration and Fixtures

Shared fixtures for all test modules.
"""

import json
import os
import sys
from pathlib import Path
from typing import Generator
import tempfile
import shutil

import pytest

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from config import Config, LLMConfig, PathConfig, AnalysisConfig
from document_loader import DocumentLoader, Document
from analyzer import Analyzer, FrameworkLoader, DimensionScore, LabEvaluation
from comparator import Comparator


@pytest.fixture
def temp_dir() -> Generator[Path, None, None]:
    """Create a temporary directory for test data."""
    temp_path = Path(tempfile.mkdtemp())
    yield temp_path
    shutil.rmtree(temp_path)


@pytest.fixture
def sample_framework(temp_dir: Path) -> Path:
    """Create a minimal framework for testing."""
    framework_dir = temp_dir / "framework"
    framework_dir.mkdir()
    
    # Create dimensions.json with categories included (matches real structure)
    framework_data = {
        "dimensions": [
            {
                "id": "test_dim_1",
                "name": "Test Dimension 1",
                "category": "test_category",
                "core_problem": "Test problem 1"
            },
            {
                "id": "test_dim_2",
                "name": "Test Dimension 2",
                "category": "test_category",
                "core_problem": "Test problem 2"
            }
        ],
        "categories": [
            {"id": "test_category", "name": "Test Category", "weight": 1.0}
        ]
    }
    with open(framework_dir / "dimensions.json", "w") as f:
        json.dump(framework_data, f)
    
    # Create rubrics.json
    rubrics = {
        "test_dim_1": {
            "levels": {
                "0": "Absent",
                "1": "Minimal",
                "2": "Moderate",
                "3": "Good",
                "4": "Excellent"
            }
        },
        "test_dim_2": {
            "levels": {
                "0": "Absent",
                "1": "Minimal",
                "2": "Moderate", 
                "3": "Good",
                "4": "Excellent"
            }
        }
    }
    with open(framework_dir / "rubrics.json", "w") as f:
        json.dump(rubrics, f)
    
    # Create categories.json (also separate file for backwards compat)
    categories = [
        {"id": "test_category", "name": "Test Category", "weight": 1.0}
    ]
    with open(framework_dir / "categories.json", "w") as f:
        json.dump({"categories": categories}, f)
    
    return framework_dir


@pytest.fixture
def sample_lab_data(temp_dir: Path) -> Path:
    """Create sample lab data for testing."""
    labs_dir = temp_dir / "data" / "labs"
    labs_dir.mkdir(parents=True)
    
    # Create test lab
    lab_dir = labs_dir / "test_lab"
    lab_dir.mkdir()
    
    # Create manifest
    manifest = {
        "lab_id": "test_lab",
        "lab_name": "Test Lab",
        "documents": [
            {
                "filename": "safety_plan.md",
                "title": "Test Safety Plan",
                "doc_type": "safety_plan",
                "source_url": "https://example.com/safety"
            }
        ]
    }
    with open(lab_dir / "manifest.json", "w") as f:
        json.dump(manifest, f)
    
    # Create document
    doc_content = """# Test Safety Plan

This is a test safety document.

## Safety Approach

We take safety seriously and have implemented measures including:
- Regular safety reviews
- External audits
- Red teaming exercises

## Alignment Research

Our alignment research focuses on:
- Interpretability
- Scalable oversight
"""
    with open(lab_dir / "safety_plan.md", "w") as f:
        f.write(doc_content)
    
    return labs_dir


@pytest.fixture
def sample_evaluations(temp_dir: Path) -> Path:
    """Create sample evaluations for testing."""
    evals_dir = temp_dir / "data" / "evaluations"
    evals_dir.mkdir(parents=True)
    
    # Create test evaluation
    evaluation = {
        "lab_id": "test_lab",
        "lab_name": "Test Lab",
        "evaluation_date": "2026-02-09",
        "overall_score": 2.5,
        "category_scores": {
            "test_category": 2.5
        },
        "dimensions": {
            "test_dim_1": {
                "score": 3,
                "confidence": "high",
                "evidence": ["Some evidence"],
                "gaps": []
            },
            "test_dim_2": {
                "score": 2,
                "confidence": "medium",
                "evidence": [],
                "gaps": ["Missing documentation"]
            }
        }
    }
    with open(evals_dir / "test_lab_preliminary.json", "w") as f:
        json.dump(evaluation, f)
    
    return evals_dir


@pytest.fixture
def test_config(temp_dir: Path, sample_framework: Path, sample_lab_data: Path, sample_evaluations: Path) -> Config:
    """Create a test configuration."""
    config = Config(
        llm=LLMConfig(provider="mock", api_key="test-key"),
        paths=PathConfig(
            project_root=temp_dir,
            framework_dir=sample_framework,
            data_dir=temp_dir / "data",
            labs_dir=sample_lab_data,
            evaluations_dir=sample_evaluations,
            output_dir=temp_dir / "output"
        ),
        analysis=AnalysisConfig(use_llm=False),
        debug=True
    )
    return config


@pytest.fixture
def real_config() -> Config:
    """Get configuration pointing to real project data."""
    project_root = Path(__file__).parent.parent
    return Config(
        llm=LLMConfig(provider="mock"),
        paths=PathConfig(project_root=project_root),
        analysis=AnalysisConfig(use_llm=False)
    )
