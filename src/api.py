"""
AI Safety Plans Comparison - REST API Server

FastAPI-based REST API for web integration and programmatic access.
"""

import json
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional, List

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

try:
    from fastapi import FastAPI, HTTPException, Query
    from fastapi.middleware.cors import CORSMiddleware
    from fastapi.responses import JSONResponse, FileResponse
    from pydantic import BaseModel
    FASTAPI_AVAILABLE = True
except ImportError:
    FASTAPI_AVAILABLE = False
    print("FastAPI not installed. Run: pip install fastapi uvicorn")

from config import get_config, Config
from document_loader import DocumentLoader
from analyzer import FrameworkLoader
from comparator import Comparator


# Pydantic models for API responses
class DimensionInfo(BaseModel):
    id: str
    name: str
    category: str
    core_problem: Optional[str] = None
    is_critical: bool = False


class LabInfo(BaseModel):
    id: str
    name: str
    documents_count: int
    has_evaluation: bool


class LabEvaluation(BaseModel):
    lab_id: str
    lab_name: str
    evaluation_date: str
    overall_score: float
    category_scores: dict
    dimensions: dict


class ComparisonSummary(BaseModel):
    labs_count: int
    average_score: float
    rankings: List[dict]
    generated_at: str


class HealthCheck(BaseModel):
    status: str
    framework_loaded: bool
    labs_count: int
    evaluations_count: int


def create_app(config: Optional[Config] = None) -> "FastAPI":
    """Create and configure the FastAPI application."""
    if not FASTAPI_AVAILABLE:
        raise RuntimeError("FastAPI not available. Install with: pip install fastapi uvicorn")
    
    if config is None:
        config = get_config()
    
    app = FastAPI(
        title="AI Safety Plans Comparison API",
        description="REST API for comparing AI lab safety plans against the Hard Problems of Alignment framework",
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc"
    )
    
    # CORS middleware for web access
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Configure appropriately for production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Initialize components
    framework = FrameworkLoader(str(config.paths.framework_dir))
    loader = DocumentLoader(str(config.paths.labs_dir))
    
    def get_comparator():
        return Comparator(
            evaluations_dir=str(config.paths.evaluations_dir),
            framework_dir=str(config.paths.framework_dir)
        )
    
    # ==================== Health & Info ====================
    
    @app.get("/", tags=["Info"])
    async def root():
        """API root - basic info."""
        return {
            "name": "AI Safety Plans Comparison API",
            "version": "1.0.0",
            "docs": "/docs"
        }
    
    @app.get("/health", response_model=HealthCheck, tags=["Info"])
    async def health_check():
        """Health check endpoint."""
        comparator = get_comparator()
        return HealthCheck(
            status="healthy",
            framework_loaded=len(framework.get_all_dimensions()) > 0,
            labs_count=len(loader.get_available_labs()),
            evaluations_count=len(comparator.evaluations)
        )
    
    # ==================== Framework Endpoints ====================
    
    @app.get("/api/dimensions", tags=["Framework"])
    async def list_dimensions(category: Optional[str] = None):
        """List all framework dimensions, optionally filtered by category."""
        dimensions = framework.get_all_dimensions()
        
        if category:
            dimensions = [d for d in dimensions if d.get("category") == category]
        
        critical_ids = config.analysis.critical_dimensions
        
        return {
            "count": len(dimensions),
            "dimensions": [
                {
                    "id": d["id"],
                    "name": d["name"],
                    "category": d["category"],
                    "is_critical": d["id"] in critical_ids
                }
                for d in dimensions
            ]
        }
    
    @app.get("/api/dimensions/{dimension_id}", tags=["Framework"])
    async def get_dimension(dimension_id: str):
        """Get details for a specific dimension."""
        dimension = framework.get_dimension(dimension_id)
        if not dimension:
            raise HTTPException(status_code=404, detail=f"Dimension not found: {dimension_id}")
        
        return dimension
    
    @app.get("/api/categories", tags=["Framework"])
    async def list_categories():
        """List all framework categories."""
        categories = framework.get_categories()
        return {
            "count": len(categories),
            "categories": categories
        }
    
    # ==================== Labs Endpoints ====================
    
    @app.get("/api/labs", tags=["Labs"])
    async def list_labs():
        """List all available labs."""
        lab_ids = loader.get_available_labs()
        comparator = get_comparator()
        
        labs = []
        for lab_id in lab_ids:
            documents = loader.load_lab_documents(lab_id)
            has_eval = lab_id in comparator.evaluations
            
            # Get lab name from manifest
            lab_dir = config.paths.labs_dir / lab_id
            manifest_path = lab_dir / "manifest.json"
            lab_name = lab_id.title()
            if manifest_path.exists():
                with open(manifest_path) as f:
                    manifest = json.load(f)
                    lab_name = manifest.get("lab_name", lab_name)
            
            labs.append({
                "id": lab_id,
                "name": lab_name,
                "documents_count": len(documents),
                "has_evaluation": has_eval
            })
        
        return {
            "count": len(labs),
            "labs": labs
        }
    
    @app.get("/api/labs/{lab_id}", tags=["Labs"])
    async def get_lab(lab_id: str):
        """Get details for a specific lab."""
        if lab_id not in loader.get_available_labs():
            raise HTTPException(status_code=404, detail=f"Lab not found: {lab_id}")
        
        documents = loader.load_lab_documents(lab_id)
        
        # Get manifest info
        lab_dir = config.paths.labs_dir / lab_id
        manifest_path = lab_dir / "manifest.json"
        manifest = {}
        if manifest_path.exists():
            with open(manifest_path) as f:
                manifest = json.load(f)
        
        return {
            "id": lab_id,
            "name": manifest.get("lab_name", lab_id.title()),
            "documents": [
                {
                    "id": doc.id,
                    "title": doc.title,
                    "type": doc.doc_type,
                    "source_url": doc.source_url
                }
                for doc in documents
            ]
        }
    
    @app.get("/api/labs/{lab_id}/evaluation", tags=["Labs"])
    async def get_lab_evaluation(lab_id: str):
        """Get evaluation for a specific lab."""
        comparator = get_comparator()
        
        if lab_id not in comparator.evaluations:
            raise HTTPException(status_code=404, detail=f"No evaluation found for: {lab_id}")
        
        return comparator.evaluations[lab_id]
    
    # ==================== Comparison Endpoints ====================
    
    @app.get("/api/comparison", tags=["Comparison"])
    async def get_comparison():
        """Get full comparison matrix."""
        comparator = get_comparator()
        
        if not comparator.evaluations:
            raise HTTPException(status_code=404, detail="No evaluations available")
        
        return {
            "matrix": comparator.generate_comparison_matrix(),
            "overall": comparator.compare_overall(),
            "generated_at": datetime.now().isoformat()
        }
    
    @app.get("/api/comparison/rankings", tags=["Comparison"])
    async def get_rankings():
        """Get overall lab rankings."""
        comparator = get_comparator()
        
        if not comparator.evaluations:
            raise HTTPException(status_code=404, detail="No evaluations available")
        
        overall = comparator.compare_overall()
        return {
            "rankings": overall["rankings"],
            "average_score": overall["average_score"],
            "labs_count": len(comparator.evaluations)
        }
    
    @app.get("/api/comparison/dimension/{dimension_id}", tags=["Comparison"])
    async def compare_dimension(dimension_id: str):
        """Compare all labs on a specific dimension."""
        comparator = get_comparator()
        
        if not comparator.evaluations:
            raise HTTPException(status_code=404, detail="No evaluations available")
        
        try:
            result = comparator.compare_dimension(dimension_id)
            return {
                "dimension_id": result.dimension_id,
                "rankings": result.rankings,
                "best_practices": result.best_practices,
                "common_gaps": result.common_gaps,
                "notable_differences": result.notable_differences
            }
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))
    
    @app.get("/api/comparison/category/{category}", tags=["Comparison"])
    async def compare_category(category: str):
        """Compare all labs on a category."""
        comparator = get_comparator()
        
        if not comparator.evaluations:
            raise HTTPException(status_code=404, detail="No evaluations available")
        
        return comparator.compare_category(category)
    
    # ==================== Export Endpoints ====================
    
    @app.get("/api/export/json", tags=["Export"])
    async def export_json():
        """Export comparison data as JSON."""
        comparator = get_comparator()
        
        if not comparator.evaluations:
            raise HTTPException(status_code=404, detail="No evaluations available")
        
        return {
            "matrix": comparator.generate_comparison_matrix(),
            "overall": comparator.compare_overall(),
            "metadata": {
                "export_date": datetime.now().isoformat(),
                "framework_version": "1.0",
                "labs_count": len(comparator.evaluations)
            }
        }
    
    return app


# Create default app instance
if FASTAPI_AVAILABLE:
    app = create_app()
else:
    app = None


def run_server(host: str = "127.0.0.1", port: int = 8000, reload: bool = False):
    """Run the API server."""
    if not FASTAPI_AVAILABLE:
        print("Error: FastAPI not installed. Run: pip install fastapi uvicorn")
        return 1
    
    try:
        import uvicorn
    except ImportError:
        print("Error: uvicorn not installed. Run: pip install uvicorn")
        return 1
    
    print(f"Starting API server at http://{host}:{port}")
    print(f"API docs available at http://{host}:{port}/docs")
    uvicorn.run("api:app", host=host, port=port, reload=reload)
    return 0


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="AI Safety Plans API Server")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind to")
    parser.add_argument("--port", type=int, default=8000, help="Port to bind to")
    parser.add_argument("--reload", action="store_true", help="Enable auto-reload")
    
    args = parser.parse_args()
    run_server(args.host, args.port, args.reload)
