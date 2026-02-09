"""
Data Collection Tools for AI Safety Plans Comparison

Utilities for collecting, organizing, and validating lab safety documentation.
"""

import json
import os
import re
from dataclasses import dataclass, field
from datetime import datetime, date
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse


@dataclass
class DocumentSource:
    """Represents a source document for collection."""
    url: str
    document_type: str
    lab_id: str
    title: Optional[str] = None
    publication_date: Optional[date] = None
    authors: list[str] = field(default_factory=list)
    notes: str = ""
    priority: int = 1  # 1=high, 2=medium, 3=low
    collected: bool = False
    collection_date: Optional[datetime] = None


# Known documentation sources for each lab
DOCUMENTATION_SOURCES = {
    "openai": [
        DocumentSource(
            url="https://openai.com/safety",
            document_type="safety_overview",
            lab_id="openai",
            title="OpenAI Safety",
            priority=1
        ),
        DocumentSource(
            url="https://openai.com/research/preparedness",
            document_type="policy",
            lab_id="openai",
            title="Preparedness Framework",
            priority=1
        ),
        DocumentSource(
            url="https://openai.com/charter",
            document_type="policy",
            lab_id="openai",
            title="OpenAI Charter",
            priority=1
        ),
        DocumentSource(
            url="https://cdn.openai.com/openai-preparedness-framework-beta.pdf",
            document_type="policy",
            lab_id="openai",
            title="Preparedness Framework (PDF)",
            priority=1
        ),
        DocumentSource(
            url="https://openai.com/blog/planning-for-agi-and-beyond",
            document_type="blog",
            lab_id="openai",
            title="Planning for AGI and Beyond",
            priority=2
        ),
        DocumentSource(
            url="https://openai.com/blog/governance-of-superintelligence",
            document_type="blog",
            lab_id="openai",
            title="Governance of Superintelligence",
            priority=2
        ),
    ],
    "anthropic": [
        DocumentSource(
            url="https://www.anthropic.com/index/responsible-scaling-policy",
            document_type="policy",
            lab_id="anthropic",
            title="Responsible Scaling Policy",
            priority=1
        ),
        DocumentSource(
            url="https://www.anthropic.com/index/core-views-on-ai-safety",
            document_type="safety_overview",
            lab_id="anthropic",
            title="Core Views on AI Safety",
            priority=1
        ),
        DocumentSource(
            url="https://www.anthropic.com/index/claudes-character",
            document_type="policy",
            lab_id="anthropic",
            title="Claude's Character",
            priority=2
        ),
        DocumentSource(
            url="https://www.anthropic.com/research",
            document_type="research",
            lab_id="anthropic",
            title="Research Overview",
            priority=2
        ),
        DocumentSource(
            url="https://arxiv.org/abs/2212.08073",
            document_type="paper",
            lab_id="anthropic",
            title="Constitutional AI",
            priority=1
        ),
        DocumentSource(
            url="https://transformer-circuits.pub/",
            document_type="research",
            lab_id="anthropic",
            title="Transformer Circuits Thread",
            priority=2
        ),
    ],
    "deepmind": [
        DocumentSource(
            url="https://deepmind.google/about/responsibility-safety/",
            document_type="safety_overview",
            lab_id="deepmind",
            title="Responsibility & Safety",
            priority=1
        ),
        DocumentSource(
            url="https://deepmind.google/discover/blog/an-early-warning-system-for-ai-risks/",
            document_type="blog",
            lab_id="deepmind",
            title="Early Warning System for AI Risks",
            priority=2
        ),
        DocumentSource(
            url="https://arxiv.org/abs/2305.15324",
            document_type="paper",
            lab_id="deepmind",
            title="Model Evaluation for Extreme Risks",
            priority=1
        ),
        DocumentSource(
            url="https://deepmind.google/discover/blog/specification-gaming/",
            document_type="blog",
            lab_id="deepmind",
            title="Specification Gaming",
            priority=2
        ),
    ],
    "meta": [
        DocumentSource(
            url="https://ai.meta.com/responsible-ai/",
            document_type="safety_overview",
            lab_id="meta",
            title="Responsible AI",
            priority=1
        ),
        DocumentSource(
            url="https://ai.meta.com/llama/purple-llama/",
            document_type="policy",
            lab_id="meta",
            title="Purple Llama",
            priority=2
        ),
        DocumentSource(
            url="https://ai.meta.com/blog/meta-llama-3-1/",
            document_type="blog",
            lab_id="meta",
            title="Llama 3.1 Release",
            priority=2
        ),
    ],
    "xai": [
        DocumentSource(
            url="https://x.ai/",
            document_type="safety_overview",
            lab_id="xai",
            title="xAI Homepage",
            priority=1
        ),
        DocumentSource(
            url="https://x.ai/blog",
            document_type="blog",
            lab_id="xai",
            title="xAI Blog",
            priority=2
        ),
    ],
    "mistral": [
        DocumentSource(
            url="https://mistral.ai/company/",
            document_type="safety_overview",
            lab_id="mistral",
            title="About Mistral AI",
            priority=1
        ),
        DocumentSource(
            url="https://docs.mistral.ai/",
            document_type="documentation",
            lab_id="mistral",
            title="Mistral Documentation",
            priority=2
        ),
    ],
}


class DataCollector:
    """Manages data collection for lab documentation."""
    
    def __init__(self, data_dir: str = "data/labs"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
    
    def get_lab_dir(self, lab_id: str) -> Path:
        """Get the data directory for a lab."""
        lab_dir = self.data_dir / lab_id
        lab_dir.mkdir(parents=True, exist_ok=True)
        return lab_dir
    
    def get_collection_status(self, lab_id: str) -> dict:
        """Get collection status for a lab."""
        lab_dir = self.get_lab_dir(lab_id)
        manifest_path = lab_dir / "manifest.json"
        
        sources = DOCUMENTATION_SOURCES.get(lab_id, [])
        
        # Check what's already collected
        collected_urls = set()
        if manifest_path.exists():
            with open(manifest_path, "r") as f:
                manifest = json.load(f)
                collected_urls = {d.get("source_url") for d in manifest.get("documents", [])}
        
        return {
            "lab_id": lab_id,
            "total_sources": len(sources),
            "collected": len([s for s in sources if s.url in collected_urls]),
            "pending_high_priority": len([
                s for s in sources 
                if s.priority == 1 and s.url not in collected_urls
            ]),
            "pending_medium_priority": len([
                s for s in sources 
                if s.priority == 2 and s.url not in collected_urls
            ]),
            "sources": [
                {
                    "url": s.url,
                    "title": s.title,
                    "priority": s.priority,
                    "collected": s.url in collected_urls
                }
                for s in sources
            ]
        }
    
    def get_all_collection_status(self) -> dict:
        """Get collection status for all labs."""
        return {
            lab_id: self.get_collection_status(lab_id)
            for lab_id in DOCUMENTATION_SOURCES
        }
    
    def add_document(
        self,
        lab_id: str,
        filename: str,
        content: str,
        source_url: Optional[str] = None,
        document_type: str = "policy",
        title: Optional[str] = None,
        publication_date: Optional[str] = None
    ) -> Path:
        """Add a document to a lab's collection."""
        lab_dir = self.get_lab_dir(lab_id)
        
        # Save document content
        doc_path = lab_dir / filename
        with open(doc_path, "w", encoding="utf-8") as f:
            f.write(content)
        
        # Update manifest
        manifest_path = lab_dir / "manifest.json"
        
        if manifest_path.exists():
            with open(manifest_path, "r") as f:
                manifest = json.load(f)
        else:
            manifest = {"lab_id": lab_id, "documents": []}
        
        # Add document metadata
        doc_entry = {
            "filename": filename,
            "source_url": source_url,
            "document_type": document_type,
            "title": title or filename,
            "publication_date": publication_date,
            "collection_date": datetime.now().isoformat(),
            "word_count": len(content.split())
        }
        
        # Check if document already exists
        existing = next(
            (d for d in manifest["documents"] if d["filename"] == filename),
            None
        )
        if existing:
            manifest["documents"].remove(existing)
        
        manifest["documents"].append(doc_entry)
        
        with open(manifest_path, "w") as f:
            json.dump(manifest, f, indent=2)
        
        return doc_path
    
    def generate_collection_checklist(self) -> str:
        """Generate a markdown checklist of all sources to collect."""
        
        lines = ["# Data Collection Checklist\n"]
        lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
        
        status = self.get_all_collection_status()
        
        for lab_id, lab_status in status.items():
            lines.append(f"\n## {lab_id.upper()}\n")
            lines.append(f"Collected: {lab_status['collected']}/{lab_status['total_sources']}\n")
            
            for source in lab_status["sources"]:
                check = "x" if source["collected"] else " "
                priority = "⚠️" if source["priority"] == 1 else ""
                lines.append(
                    f"- [{check}] {priority} [{source['title']}]({source['url']})"
                )
        
        return "\n".join(lines)
    
    def validate_collection(self, lab_id: str) -> dict:
        """Validate collected documents for a lab."""
        lab_dir = self.get_lab_dir(lab_id)
        manifest_path = lab_dir / "manifest.json"
        
        issues = []
        
        if not manifest_path.exists():
            return {"valid": False, "issues": ["No manifest.json found"]}
        
        with open(manifest_path, "r") as f:
            manifest = json.load(f)
        
        for doc in manifest.get("documents", []):
            filename = doc.get("filename")
            doc_path = lab_dir / filename
            
            if not doc_path.exists():
                issues.append(f"Missing file: {filename}")
                continue
            
            # Check file size
            size = doc_path.stat().st_size
            if size < 100:
                issues.append(f"Suspiciously small file: {filename} ({size} bytes)")
            
            # Check content
            with open(doc_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            if len(content.split()) < 50:
                issues.append(f"Very short document: {filename} ({len(content.split())} words)")
            
            # Check for common errors
            if "404" in content.lower() or "not found" in content.lower()[:200]:
                issues.append(f"Possible 404 content: {filename}")
        
        return {
            "valid": len(issues) == 0,
            "document_count": len(manifest.get("documents", [])),
            "issues": issues
        }


def generate_collection_report(data_dir: str = "data/labs") -> str:
    """Generate a collection status report."""
    collector = DataCollector(data_dir)
    status = collector.get_all_collection_status()
    
    lines = [
        "# Data Collection Status Report\n",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n",
        "## Summary\n",
        "| Lab | Collected | High Priority Pending | Status |",
        "|-----|-----------|----------------------|--------|"
    ]
    
    for lab_id, lab_status in status.items():
        collected = lab_status["collected"]
        total = lab_status["total_sources"]
        high_pending = lab_status["pending_high_priority"]
        
        if collected == total:
            status_emoji = "✅"
        elif high_pending == 0:
            status_emoji = "🔶"
        else:
            status_emoji = "❌"
        
        lines.append(f"| {lab_id} | {collected}/{total} | {high_pending} | {status_emoji} |")
    
    # Validation
    lines.append("\n## Validation Results\n")
    
    for lab_id in status:
        validation = collector.validate_collection(lab_id)
        
        if validation["valid"]:
            lines.append(f"**{lab_id}**: ✅ Valid ({validation['document_count']} documents)\n")
        else:
            lines.append(f"**{lab_id}**: ❌ Issues found\n")
            for issue in validation["issues"]:
                lines.append(f"  - {issue}")
            lines.append("")
    
    return "\n".join(lines)


# CLI interface
if __name__ == "__main__":
    import sys
    
    collector = DataCollector()
    
    if len(sys.argv) < 2:
        print("Usage: python data_collector.py [status|checklist|validate|report]")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "status":
        status = collector.get_all_collection_status()
        print(json.dumps(status, indent=2))
    
    elif command == "checklist":
        print(collector.generate_collection_checklist())
    
    elif command == "validate":
        lab_id = sys.argv[2] if len(sys.argv) > 2 else None
        
        if lab_id:
            result = collector.validate_collection(lab_id)
            print(json.dumps(result, indent=2))
        else:
            for lab in DOCUMENTATION_SOURCES:
                result = collector.validate_collection(lab)
                status = "✓" if result["valid"] else "✗"
                print(f"{status} {lab}: {result}")
    
    elif command == "report":
        print(generate_collection_report())
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
