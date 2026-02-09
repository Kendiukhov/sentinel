"""
Tests for API Module
"""

import pytest
from pathlib import Path
import sys

# Check if FastAPI is available
try:
    from fastapi.testclient import TestClient
    FASTAPI_AVAILABLE = True
except ImportError:
    FASTAPI_AVAILABLE = False

if FASTAPI_AVAILABLE:
    sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
    from api import create_app
    from config import Config, LLMConfig, PathConfig, AnalysisConfig


@pytest.fixture
def api_client(real_config):
    """Create a test client for the API."""
    if not FASTAPI_AVAILABLE:
        pytest.skip("FastAPI not installed")
    
    app = create_app(real_config)
    return TestClient(app)


@pytest.mark.skipif(not FASTAPI_AVAILABLE, reason="FastAPI not installed")
class TestAPIEndpoints:
    """Tests for API endpoints."""
    
    def test_root(self, api_client):
        """Test root endpoint."""
        response = api_client.get("/")
        
        assert response.status_code == 200
        data = response.json()
        assert "name" in data
        assert data["docs"] == "/docs"
    
    def test_health(self, api_client):
        """Test health check endpoint."""
        response = api_client.get("/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["framework_loaded"] == True
        assert data["labs_count"] >= 6
    
    def test_list_dimensions(self, api_client):
        """Test listing dimensions."""
        response = api_client.get("/api/dimensions")
        
        assert response.status_code == 200
        data = response.json()
        assert data["count"] == 21
        assert len(data["dimensions"]) == 21
    
    def test_list_dimensions_by_category(self, api_client):
        """Test filtering dimensions by category."""
        response = api_client.get("/api/dimensions?category=technical_alignment")
        
        assert response.status_code == 200
        data = response.json()
        assert all(d["category"] == "technical_alignment" for d in data["dimensions"])
    
    def test_get_dimension(self, api_client):
        """Test getting a specific dimension."""
        response = api_client.get("/api/dimensions/deceptive_alignment")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == "deceptive_alignment"
        assert "name" in data
    
    def test_get_nonexistent_dimension(self, api_client):
        """Test getting a non-existent dimension."""
        response = api_client.get("/api/dimensions/nonexistent")
        
        assert response.status_code == 404
    
    def test_list_categories(self, api_client):
        """Test listing categories."""
        response = api_client.get("/api/categories")
        
        assert response.status_code == 200
        data = response.json()
        assert data["count"] == 3
    
    def test_list_labs(self, api_client):
        """Test listing labs."""
        response = api_client.get("/api/labs")
        
        assert response.status_code == 200
        data = response.json()
        assert data["count"] >= 6
        
        lab_ids = [lab["id"] for lab in data["labs"]]
        assert "anthropic" in lab_ids
        assert "openai" in lab_ids
    
    def test_get_lab(self, api_client):
        """Test getting a specific lab."""
        response = api_client.get("/api/labs/anthropic")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == "anthropic"
        assert "documents" in data
    
    def test_get_lab_evaluation(self, api_client):
        """Test getting lab evaluation."""
        response = api_client.get("/api/labs/anthropic/evaluation")
        
        assert response.status_code == 200
        data = response.json()
        assert data["lab_id"] == "anthropic"
        assert data["overall_score"] >= 3.0
    
    def test_get_comparison(self, api_client):
        """Test getting comparison."""
        response = api_client.get("/api/comparison")
        
        assert response.status_code == 200
        data = response.json()
        assert "matrix" in data
        assert "overall" in data
    
    def test_get_rankings(self, api_client):
        """Test getting rankings."""
        response = api_client.get("/api/comparison/rankings")
        
        assert response.status_code == 200
        data = response.json()
        assert "rankings" in data
        assert data["rankings"][0]["lab_name"] == "Anthropic"
    
    def test_compare_dimension(self, api_client):
        """Test comparing specific dimension."""
        response = api_client.get("/api/comparison/dimension/interpretability")
        
        assert response.status_code == 200
        data = response.json()
        assert data["dimension_id"] == "interpretability"
        assert "rankings" in data
    
    def test_export_json(self, api_client):
        """Test JSON export."""
        response = api_client.get("/api/export/json")
        
        assert response.status_code == 200
        data = response.json()
        assert "matrix" in data
        assert "metadata" in data
