"""
Document Loader for AI Safety Plans Comparison

Handles loading and processing safety plan documents from various sources
including markdown files, PDFs, and HTML.
"""

import os
import json
from pathlib import Path
from dataclasses import dataclass
from typing import Generator, Optional
import re


@dataclass
class Document:
    """Represents a loaded document."""
    id: str
    lab_id: str
    title: str
    source_url: str
    content: str
    doc_type: str  # safety_plan, policy, blog_post, research_paper
    date: str = ""
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "lab_id": self.lab_id,
            "title": self.title,
            "source_url": self.source_url,
            "content": self.content,
            "doc_type": self.doc_type,
            "date": self.date
        }


class DocumentLoader:
    """Load and process safety plan documents."""
    
    def __init__(self, data_dir: str = "data/labs"):
        self.data_dir = Path(data_dir)
    
    def load_lab_documents(self, lab_id: str) -> list[Document]:
        """Load all documents for a specific lab."""
        lab_dir = self.data_dir / lab_id
        if not lab_dir.exists():
            return []
        
        documents = []
        
        # Load markdown files
        for md_file in lab_dir.glob("*.md"):
            doc = self._load_markdown(md_file, lab_id)
            if doc:
                documents.append(doc)
        
        # Load from manifest if exists
        manifest_path = lab_dir / "manifest.json"
        if manifest_path.exists():
            with open(manifest_path, "r") as f:
                manifest = json.load(f)
            for doc_info in manifest.get("documents", []):
                doc_path = lab_dir / doc_info["filename"]
                if doc_path.exists():
                    doc = self._load_from_manifest(doc_path, lab_id, doc_info)
                    if doc:
                        documents.append(doc)
        
        return documents
    
    def _load_markdown(self, filepath: Path, lab_id: str) -> Optional[Document]:
        """Load a markdown file as a document."""
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Extract title from first heading
            title_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
            title = title_match.group(1) if title_match else filepath.stem
            
            return Document(
                id=f"{lab_id}_{filepath.stem}",
                lab_id=lab_id,
                title=title,
                source_url="",
                content=content,
                doc_type="safety_plan"
            )
        except Exception as e:
            print(f"Error loading {filepath}: {e}")
            return None
    
    def _load_from_manifest(
        self, 
        filepath: Path, 
        lab_id: str, 
        doc_info: dict
    ) -> Optional[Document]:
        """Load a document with metadata from manifest."""
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            
            return Document(
                id=doc_info.get("id", f"{lab_id}_{filepath.stem}"),
                lab_id=lab_id,
                title=doc_info.get("title", filepath.stem),
                source_url=doc_info.get("source_url", ""),
                content=content,
                doc_type=doc_info.get("doc_type", "safety_plan"),
                date=doc_info.get("date", "")
            )
        except Exception as e:
            print(f"Error loading {filepath}: {e}")
            return None
    
    def get_available_labs(self) -> list[str]:
        """Get list of available lab IDs."""
        if not self.data_dir.exists():
            return []
        return [
            d.name for d in self.data_dir.iterdir() 
            if d.is_dir() and not d.name.startswith(".")
        ]
    
    def chunk_document(
        self, 
        document: Document, 
        chunk_size: int = 4000,
        overlap: int = 200
    ) -> Generator[str, None, None]:
        """Split a document into overlapping chunks for processing."""
        content = document.content
        
        if len(content) <= chunk_size:
            yield content
            return
        
        start = 0
        while start < len(content):
            end = start + chunk_size
            
            # Try to break at paragraph boundary
            if end < len(content):
                para_break = content.rfind("\n\n", start, end)
                if para_break > start + chunk_size // 2:
                    end = para_break + 2
            
            yield content[start:end]
            start = end - overlap


def create_lab_directory(lab_id: str, lab_name: str, data_dir: str = "data/labs"):
    """Create a directory structure for a new lab."""
    lab_dir = Path(data_dir) / lab_id
    lab_dir.mkdir(parents=True, exist_ok=True)
    
    # Create manifest template
    manifest = {
        "lab_id": lab_id,
        "lab_name": lab_name,
        "documents": []
    }
    
    with open(lab_dir / "manifest.json", "w") as f:
        json.dump(manifest, f, indent=2)
    
    # Create README template
    readme = f"""# {lab_name} Safety Documentation

This directory contains safety-related documentation for {lab_name}.

## Documents

Add safety plans, policies, blog posts, and research papers here.

## Manifest

Edit `manifest.json` to add document metadata including:
- Source URLs
- Document types (safety_plan, policy, blog_post, research_paper)
- Publication dates
"""
    
    with open(lab_dir / "README.md", "w") as f:
        f.write(readme)
    
    return lab_dir


if __name__ == "__main__":
    # Create directories for major labs
    labs = [
        ("openai", "OpenAI"),
        ("anthropic", "Anthropic"),
        ("deepmind", "Google DeepMind"),
        ("meta", "Meta AI"),
        ("xai", "xAI"),
        ("mistral", "Mistral AI"),
    ]
    
    for lab_id, lab_name in labs:
        path = create_lab_directory(lab_id, lab_name)
        print(f"Created: {path}")
