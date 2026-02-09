"""
Tests for Document Loader Module
"""

import pytest
from pathlib import Path

from document_loader import DocumentLoader, Document, create_lab_directory


class TestDocument:
    """Tests for Document dataclass."""
    
    def test_document_creation(self):
        """Test creating a Document."""
        doc = Document(
            id="test_doc",
            lab_id="test_lab",
            title="Test Document",
            source_url="https://example.com",
            content="Test content",
            doc_type="policy"
        )
        
        assert doc.id == "test_doc"
        assert doc.lab_id == "test_lab"
        assert doc.title == "Test Document"
        assert doc.content == "Test content"
    
    def test_document_to_dict(self):
        """Test Document serialization."""
        doc = Document(
            id="test_doc",
            lab_id="test_lab",
            title="Test Document",
            source_url="https://example.com",
            content="Test content",
            doc_type="policy",
            date="2026-01-01"
        )
        
        data = doc.to_dict()
        
        assert isinstance(data, dict)
        assert data["id"] == "test_doc"
        assert data["date"] == "2026-01-01"


class TestDocumentLoader:
    """Tests for DocumentLoader class."""
    
    def test_get_available_labs(self, sample_lab_data: Path):
        """Test listing available labs."""
        loader = DocumentLoader(str(sample_lab_data))
        labs = loader.get_available_labs()
        
        assert "test_lab" in labs
    
    def test_load_lab_documents(self, sample_lab_data: Path):
        """Test loading documents for a lab."""
        loader = DocumentLoader(str(sample_lab_data))
        documents = loader.load_lab_documents("test_lab")
        
        assert len(documents) > 0
        assert any(doc.title == "Test Safety Plan" for doc in documents)
    
    def test_load_nonexistent_lab(self, sample_lab_data: Path):
        """Test loading documents for non-existent lab."""
        loader = DocumentLoader(str(sample_lab_data))
        documents = loader.load_lab_documents("nonexistent_lab")
        
        assert documents == []
    
    def test_chunk_document(self, sample_lab_data: Path):
        """Test document chunking."""
        loader = DocumentLoader(str(sample_lab_data))
        
        # Create a large document
        doc = Document(
            id="large_doc",
            lab_id="test",
            title="Large Document",
            source_url="",
            content="A" * 10000,  # 10k characters
            doc_type="policy"
        )
        
        chunks = list(loader.chunk_document(doc, chunk_size=1000, overlap=100))
        
        assert len(chunks) > 1
        # All content should be covered
        total_unique = sum(len(c) for c in chunks)
        # Due to overlap, total should be more than original
        assert total_unique >= len(doc.content)


class TestCreateLabDirectory:
    """Tests for lab directory creation."""
    
    def test_create_lab_directory(self, temp_dir: Path):
        """Test creating a new lab directory."""
        data_dir = temp_dir / "labs"
        data_dir.mkdir()
        
        lab_path = create_lab_directory("new_lab", "New Lab", str(data_dir))
        
        assert lab_path.exists()
        assert (lab_path / "manifest.json").exists()
        assert (lab_path / "README.md").exists()


class TestRealData:
    """Tests against real project data."""
    
    def test_load_real_labs(self, real_config):
        """Test loading real lab data."""
        loader = DocumentLoader(str(real_config.paths.labs_dir))
        labs = loader.get_available_labs()
        
        # Should have at least the 6 documented labs
        assert len(labs) >= 6
        assert "anthropic" in labs
        assert "deepmind" in labs
        assert "openai" in labs
    
    def test_load_anthropic_documents(self, real_config):
        """Test loading Anthropic's documents."""
        loader = DocumentLoader(str(real_config.paths.labs_dir))
        documents = loader.load_lab_documents("anthropic")
        
        assert len(documents) > 0
        # Should have the RSP document
        titles = [doc.title for doc in documents]
        assert any("Views" in t or "RSP" in t or "Scaling" in t for t in titles)
