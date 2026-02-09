"""
LLM Integration Module for AI Safety Plans Analysis

Provides integration with various LLM APIs for automated analysis
of lab documentation against the Hard Problems of Alignment framework.
"""

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional, Any
from abc import ABC, abstractmethod
import re


@dataclass
class AnalysisRequest:
    """Request structure for dimension analysis."""
    dimension_id: str
    dimension_name: str
    core_problem: str
    key_questions: list[str]
    adequacy_levels: dict[str, str]
    red_flags: list[str]
    green_flags: list[str]
    documents: list[str]
    lab_id: str
    
    
@dataclass  
class AnalysisResponse:
    """Response structure from LLM analysis."""
    dimension_id: str
    score: int  # 0-4
    confidence: float  # 0.0-1.0
    reasoning: str
    evidence_quotes: list[str]
    red_flags_found: list[str]
    green_flags_found: list[str]
    gaps: list[str]
    raw_response: Optional[str] = None


class LLMClient(ABC):
    """Abstract base class for LLM API clients."""
    
    @abstractmethod
    def analyze(self, prompt: str, system_prompt: str = "") -> str:
        """Send prompt to LLM and return response."""
        pass
    
    @abstractmethod  
    def get_model_name(self) -> str:
        """Return the model identifier."""
        pass


class OpenAIClient(LLMClient):
    """OpenAI API client implementation."""
    
    def __init__(
        self, 
        api_key: Optional[str] = None,
        model: str = "gpt-4-turbo-preview",
        temperature: float = 0.3
    ):
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
        self.model = model
        self.temperature = temperature
        
        if not self.api_key:
            raise ValueError("OpenAI API key required")
    
    def analyze(self, prompt: str, system_prompt: str = "") -> str:
        try:
            import openai
            client = openai.OpenAI(api_key=self.api_key)
            
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            response = client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=4096
            )
            
            return response.choices[0].message.content
            
        except ImportError:
            raise ImportError("openai package required: pip install openai")
    
    def get_model_name(self) -> str:
        return f"openai/{self.model}"


class AnthropicClient(LLMClient):
    """Anthropic API client implementation."""
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "claude-3-opus-20240229",
        temperature: float = 0.3
    ):
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        self.model = model
        self.temperature = temperature
        
        if not self.api_key:
            raise ValueError("Anthropic API key required")
    
    def analyze(self, prompt: str, system_prompt: str = "") -> str:
        try:
            import anthropic
            client = anthropic.Anthropic(api_key=self.api_key)
            
            response = client.messages.create(
                model=self.model,
                max_tokens=4096,
                system=system_prompt if system_prompt else "You are an expert AI safety analyst.",
                messages=[{"role": "user", "content": prompt}],
                temperature=self.temperature
            )
            
            return response.content[0].text
            
        except ImportError:
            raise ImportError("anthropic package required: pip install anthropic")
    
    def get_model_name(self) -> str:
        return f"anthropic/{self.model}"


class MockClient(LLMClient):
    """Mock client for testing without API calls."""
    
    def __init__(self, responses: Optional[dict] = None):
        self.responses = responses or {}
        self.call_log: list[dict] = []
    
    def analyze(self, prompt: str, system_prompt: str = "") -> str:
        self.call_log.append({
            "prompt": prompt,
            "system_prompt": system_prompt
        })
        
        # Return predefined response if available
        for key, response in self.responses.items():
            if key in prompt:
                return response
        
        # Default mock response
        return json.dumps({
            "score": 2,
            "confidence": 0.5,
            "reasoning": "Mock analysis - this is a placeholder response",
            "evidence_quotes": ["[mock quote]"],
            "red_flags_found": [],
            "green_flags_found": [],
            "gaps": ["No actual analysis performed"]
        })
    
    def get_model_name(self) -> str:
        return "mock/testing"


class PromptBuilder:
    """Builds analysis prompts for LLM evaluation."""
    
    SYSTEM_PROMPT = """You are an expert AI safety analyst evaluating AI lab safety plans 
against the Hard Problems of Alignment framework. You must:

1. Evaluate evidence objectively and thoroughly
2. Cite specific quotes from the provided documentation
3. Apply the adequacy scale strictly - most labs score 1-2 on most dimensions
4. Identify gaps in documentation, not just what's present
5. Be skeptical of vague commitments without substance
6. Distinguish between research *about* a problem vs *solving* the problem

The adequacy scale:
- 0 (Absent): No acknowledgment of the problem
- 1 (Token): Surface-level acknowledgment, no substantive work
- 2 (Improving): Genuine effort but structurally inadequate
- 3 (Adequate): Comprehensive approach that might actually work
- 4 (Excellent): Beyond needed, sets the standard (rare)

Be calibrated: Score 3-4 should be rare and require strong evidence.
"""

    ANALYSIS_TEMPLATE = """# Dimension Analysis Task

## Dimension: {dimension_name}

### Core Problem
{core_problem}

### Key Questions to Evaluate
{key_questions}

### Scoring Criteria
{adequacy_levels}

### Red Flags to Watch For
{red_flags}

### Green Flags (Positive Indicators)
{green_flags}

---

## Lab Documentation to Analyze

{documents}

---

## Your Task

Analyze the above documentation for the lab's approach to "{dimension_name}".

Respond in the following JSON format ONLY (no other text):
```json
{{
  "score": <0-4>,
  "confidence": <0.0-1.0>,
  "reasoning": "<detailed explanation of your score, 2-4 paragraphs>",
  "evidence_quotes": ["<direct quote 1>", "<direct quote 2>", ...],
  "red_flags_found": ["<specific red flag observed>", ...],
  "green_flags_found": ["<specific green flag observed>", ...],
  "gaps": ["<what's missing from their approach>", ...]
}}
```

Be rigorous and skeptical. Most labs should score 1-2 on most dimensions.
"""

    @classmethod
    def build_analysis_prompt(cls, request: AnalysisRequest) -> str:
        """Build the full analysis prompt for a dimension."""
        
        # Format key questions
        key_questions = "\n".join(f"- {q}" for q in request.key_questions)
        
        # Format adequacy levels
        adequacy_levels = "\n".join(
            f"- **{level}**: {desc}" 
            for level, desc in request.adequacy_levels.items()
        )
        
        # Format flags
        red_flags = "\n".join(f"- {f}" for f in request.red_flags)
        green_flags = "\n".join(f"- {f}" for f in request.green_flags)
        
        # Format documents
        documents = "\n\n---\n\n".join(
            f"### Document {i+1}\n\n{doc}" 
            for i, doc in enumerate(request.documents)
        )
        
        return cls.ANALYSIS_TEMPLATE.format(
            dimension_name=request.dimension_name,
            core_problem=request.core_problem,
            key_questions=key_questions,
            adequacy_levels=adequacy_levels,
            red_flags=red_flags,
            green_flags=green_flags,
            documents=documents
        )


class ResponseParser:
    """Parses LLM responses into structured AnalysisResponse objects."""
    
    @staticmethod
    def parse(dimension_id: str, raw_response: str) -> AnalysisResponse:
        """Parse LLM response into AnalysisResponse."""
        
        # Try to extract JSON from response
        json_match = re.search(r'```json\s*(.*?)\s*```', raw_response, re.DOTALL)
        
        if json_match:
            json_str = json_match.group(1)
        else:
            # Try to parse entire response as JSON
            json_str = raw_response.strip()
        
        try:
            data = json.loads(json_str)
            
            return AnalysisResponse(
                dimension_id=dimension_id,
                score=int(data.get("score", 1)),
                confidence=float(data.get("confidence", 0.5)),
                reasoning=data.get("reasoning", ""),
                evidence_quotes=data.get("evidence_quotes", []),
                red_flags_found=data.get("red_flags_found", []),
                green_flags_found=data.get("green_flags_found", []),
                gaps=data.get("gaps", []),
                raw_response=raw_response
            )
            
        except json.JSONDecodeError as e:
            # Return low-confidence response if parsing fails
            return AnalysisResponse(
                dimension_id=dimension_id,
                score=1,
                confidence=0.2,
                reasoning=f"Failed to parse LLM response: {str(e)}",
                evidence_quotes=[],
                red_flags_found=[],
                green_flags_found=["Parsing error - needs manual review"],
                gaps=[],
                raw_response=raw_response
            )


class MultiModelAnalyzer:
    """Runs analysis across multiple LLM models for verification."""
    
    def __init__(self, clients: list[LLMClient]):
        self.clients = clients
        
    def analyze_with_consensus(
        self, 
        request: AnalysisRequest,
        require_agreement: bool = True
    ) -> dict:
        """Run analysis on multiple models and check for consensus."""
        
        prompt = PromptBuilder.build_analysis_prompt(request)
        system_prompt = PromptBuilder.SYSTEM_PROMPT
        
        responses = []
        
        for client in self.clients:
            try:
                raw = client.analyze(prompt, system_prompt)
                parsed = ResponseParser.parse(request.dimension_id, raw)
                responses.append({
                    "model": client.get_model_name(),
                    "response": parsed
                })
            except Exception as e:
                responses.append({
                    "model": client.get_model_name(),
                    "error": str(e)
                })
        
        # Calculate consensus
        valid_responses = [r for r in responses if "response" in r]
        
        if not valid_responses:
            return {
                "consensus": False,
                "error": "All models failed",
                "responses": responses
            }
        
        scores = [r["response"].score for r in valid_responses]
        avg_score = sum(scores) / len(scores)
        score_spread = max(scores) - min(scores)
        
        # Consensus if spread <= 1
        has_consensus = score_spread <= 1
        
        # Calculate combined confidence
        confidences = [r["response"].confidence for r in valid_responses]
        
        if has_consensus:
            combined_confidence = sum(confidences) / len(confidences)
        else:
            # Lower confidence when models disagree
            combined_confidence = min(confidences) * 0.5
        
        return {
            "consensus": has_consensus,
            "score_spread": score_spread,
            "average_score": round(avg_score),
            "combined_confidence": combined_confidence,
            "responses": responses,
            "all_reasoning": [r["response"].reasoning for r in valid_responses],
            "all_quotes": list(set(
                q for r in valid_responses 
                for q in r["response"].evidence_quotes
            ))
        }


class LLMIntegration:
    """Main integration class for LLM-based analysis."""
    
    def __init__(
        self,
        framework_dir: str = "framework",
        primary_client: Optional[LLMClient] = None,
        verification_client: Optional[LLMClient] = None
    ):
        self.framework_dir = Path(framework_dir)
        self.primary_client = primary_client
        self.verification_client = verification_client
        
        # Load framework
        self._load_framework()
    
    def _load_framework(self):
        """Load dimensions and rubrics from framework files."""
        
        with open(self.framework_dir / "dimensions.json", "r") as f:
            self.framework_data = json.load(f)
        
        self.dimensions = {
            d["id"]: d for d in self.framework_data["dimensions"]
        }
    
    def analyze_dimension(
        self,
        dimension_id: str,
        documents: list[str],
        lab_id: str
    ) -> AnalysisResponse:
        """Analyze a single dimension for a lab."""
        
        if not self.primary_client:
            raise ValueError("No LLM client configured")
        
        dimension = self.dimensions.get(dimension_id)
        if not dimension:
            raise ValueError(f"Unknown dimension: {dimension_id}")
        
        request = AnalysisRequest(
            dimension_id=dimension_id,
            dimension_name=dimension["name"],
            core_problem=dimension["core_problem"],
            key_questions=dimension["key_questions"],
            adequacy_levels=dimension["adequacy_levels"],
            red_flags=dimension.get("red_flags", []),
            green_flags=dimension.get("green_flags", []),
            documents=documents,
            lab_id=lab_id
        )
        
        prompt = PromptBuilder.build_analysis_prompt(request)
        raw_response = self.primary_client.analyze(
            prompt, 
            PromptBuilder.SYSTEM_PROMPT
        )
        
        return ResponseParser.parse(dimension_id, raw_response)
    
    def analyze_dimension_with_verification(
        self,
        dimension_id: str,
        documents: list[str],
        lab_id: str
    ) -> dict:
        """Analyze with primary and verification models."""
        
        clients = [self.primary_client]
        if self.verification_client:
            clients.append(self.verification_client)
        
        analyzer = MultiModelAnalyzer(clients)
        
        dimension = self.dimensions.get(dimension_id)
        if not dimension:
            raise ValueError(f"Unknown dimension: {dimension_id}")
        
        request = AnalysisRequest(
            dimension_id=dimension_id,
            dimension_name=dimension["name"],
            core_problem=dimension["core_problem"],
            key_questions=dimension["key_questions"],
            adequacy_levels=dimension["adequacy_levels"],
            red_flags=dimension.get("red_flags", []),
            green_flags=dimension.get("green_flags", []),
            documents=documents,
            lab_id=lab_id
        )
        
        return analyzer.analyze_with_consensus(request)
    
    def analyze_all_dimensions(
        self,
        documents: list[str],
        lab_id: str,
        verify: bool = False
    ) -> dict[str, Any]:
        """Analyze all dimensions for a lab."""
        
        results = {}
        
        for dim_id in self.dimensions:
            try:
                if verify and self.verification_client:
                    result = self.analyze_dimension_with_verification(
                        dim_id, documents, lab_id
                    )
                else:
                    response = self.analyze_dimension(dim_id, documents, lab_id)
                    result = {
                        "score": response.score,
                        "confidence": response.confidence,
                        "reasoning": response.reasoning,
                        "evidence": response.evidence_quotes,
                        "red_flags": response.red_flags_found,
                        "green_flags": response.green_flags_found,
                        "gaps": response.gaps
                    }
                
                results[dim_id] = result
                
            except Exception as e:
                results[dim_id] = {
                    "error": str(e),
                    "score": None,
                    "confidence": 0
                }
        
        return results


# Factory function for easy client creation
def create_client(
    provider: str = "openai",
    api_key: Optional[str] = None,
    model: Optional[str] = None,
    **kwargs
) -> LLMClient:
    """Create an LLM client based on provider name."""
    
    if provider == "openai":
        return OpenAIClient(
            api_key=api_key,
            model=model or "gpt-4-turbo-preview",
            **kwargs
        )
    elif provider == "anthropic":
        return AnthropicClient(
            api_key=api_key,
            model=model or "claude-3-opus-20240229",
            **kwargs
        )
    elif provider == "mock":
        return MockClient(**kwargs)
    else:
        raise ValueError(f"Unknown provider: {provider}")


# Example usage
if __name__ == "__main__":
    # Test with mock client
    mock = MockClient()
    integration = LLMIntegration(
        framework_dir="framework",
        primary_client=mock
    )
    
    # Example analysis
    result = integration.analyze_dimension(
        dimension_id="interpretability_gap",
        documents=["Example document content about interpretability..."],
        lab_id="test_lab"
    )
    
    print(f"Score: {result.score}")
    print(f"Confidence: {result.confidence}")
    print(f"Reasoning: {result.reasoning}")
