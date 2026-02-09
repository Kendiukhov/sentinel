"""
Configuration Management for AI Safety Plans Comparison

Handles environment variables, API keys, and system configuration.
"""

import os
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional
import json


@dataclass
class LLMConfig:
    """Configuration for LLM providers."""
    provider: str = "openai"  # openai, anthropic, mock
    model: str = ""
    api_key: str = ""
    temperature: float = 0.3
    max_tokens: int = 4096
    
    def __post_init__(self):
        if not self.model:
            self.model = self._default_model()
    
    def _default_model(self) -> str:
        defaults = {
            "openai": "gpt-4-turbo-preview",
            "anthropic": "claude-3-opus-20240229",
            "mock": "mock-model"
        }
        return defaults.get(self.provider, "gpt-4-turbo-preview")


@dataclass 
class PathConfig:
    """Path configuration for project directories."""
    project_root: Path = field(default_factory=lambda: Path(__file__).parent.parent)
    framework_dir: Path = field(default=None)
    data_dir: Path = field(default=None)
    labs_dir: Path = field(default=None)
    evaluations_dir: Path = field(default=None)
    output_dir: Path = field(default=None)
    
    def __post_init__(self):
        if self.framework_dir is None:
            self.framework_dir = self.project_root / "framework"
        if self.data_dir is None:
            self.data_dir = self.project_root / "data"
        if self.labs_dir is None:
            self.labs_dir = self.data_dir / "labs"
        if self.evaluations_dir is None:
            self.evaluations_dir = self.data_dir / "evaluations"
        if self.output_dir is None:
            self.output_dir = self.project_root / "output"
    
    def ensure_dirs(self):
        """Create directories if they don't exist."""
        for path in [self.labs_dir, self.evaluations_dir, self.output_dir]:
            path.mkdir(parents=True, exist_ok=True)


@dataclass
class AnalysisConfig:
    """Configuration for analysis behavior."""
    use_llm: bool = True
    require_consensus: bool = False  # Require multiple LLMs to agree
    min_confidence: float = 0.5
    critical_dimensions: list = field(default_factory=lambda: [
        "distributional_shift",
        "first_critical_try", 
        "inner_alignment",
        "deceptive_alignment",
        "sharp_left_turn",
        "trustworthy_command",
        "alignment_mindset"
    ])
    critical_weight: float = 1.5


@dataclass
class Config:
    """Main configuration class."""
    llm: LLMConfig = field(default_factory=LLMConfig)
    paths: PathConfig = field(default_factory=PathConfig)
    analysis: AnalysisConfig = field(default_factory=AnalysisConfig)
    debug: bool = False
    verbose: bool = False
    
    @classmethod
    def from_env(cls) -> "Config":
        """Create configuration from environment variables."""
        config = cls()
        
        # LLM configuration
        config.llm.provider = os.getenv("LLM_PROVIDER", "openai")
        config.llm.api_key = os.getenv(
            f"{config.llm.provider.upper()}_API_KEY",
            os.getenv("OPENAI_API_KEY", "")
        )
        config.llm.model = os.getenv("LLM_MODEL", config.llm._default_model())
        config.llm.temperature = float(os.getenv("LLM_TEMPERATURE", "0.3"))
        
        # Path overrides
        if root := os.getenv("PROJECT_ROOT"):
            config.paths = PathConfig(project_root=Path(root))
        
        # Debug mode
        config.debug = os.getenv("DEBUG", "").lower() in ("true", "1", "yes")
        config.verbose = os.getenv("VERBOSE", "").lower() in ("true", "1", "yes")
        
        return config
    
    @classmethod
    def from_file(cls, config_path: str) -> "Config":
        """Load configuration from JSON file."""
        with open(config_path, "r") as f:
            data = json.load(f)
        
        config = cls()
        
        if "llm" in data:
            config.llm = LLMConfig(**data["llm"])
        if "paths" in data:
            paths_data = {k: Path(v) for k, v in data["paths"].items()}
            config.paths = PathConfig(**paths_data)
        if "analysis" in data:
            config.analysis = AnalysisConfig(**data["analysis"])
        
        config.debug = data.get("debug", False)
        config.verbose = data.get("verbose", False)
        
        return config
    
    def to_dict(self) -> dict:
        """Convert config to dictionary."""
        return {
            "llm": {
                "provider": self.llm.provider,
                "model": self.llm.model,
                "temperature": self.llm.temperature,
                "max_tokens": self.llm.max_tokens
            },
            "paths": {
                "project_root": str(self.paths.project_root),
                "framework_dir": str(self.paths.framework_dir),
                "data_dir": str(self.paths.data_dir),
                "labs_dir": str(self.paths.labs_dir),
                "evaluations_dir": str(self.paths.evaluations_dir),
                "output_dir": str(self.paths.output_dir)
            },
            "analysis": {
                "use_llm": self.analysis.use_llm,
                "require_consensus": self.analysis.require_consensus,
                "min_confidence": self.analysis.min_confidence,
                "critical_dimensions": self.analysis.critical_dimensions,
                "critical_weight": self.analysis.critical_weight
            },
            "debug": self.debug,
            "verbose": self.verbose
        }
    
    def save(self, config_path: str):
        """Save configuration to JSON file."""
        with open(config_path, "w") as f:
            json.dump(self.to_dict(), f, indent=2)
    
    def validate(self) -> list[str]:
        """Validate configuration and return list of issues."""
        issues = []
        
        # Check API key
        if self.analysis.use_llm and not self.llm.api_key:
            issues.append(
                f"LLM analysis enabled but no API key found. "
                f"Set {self.llm.provider.upper()}_API_KEY environment variable."
            )
        
        # Check directories
        if not self.paths.framework_dir.exists():
            issues.append(f"Framework directory not found: {self.paths.framework_dir}")
        
        return issues


# Global default configuration
_config: Optional[Config] = None


def get_config() -> Config:
    """Get the global configuration instance."""
    global _config
    if _config is None:
        _config = Config.from_env()
    return _config


def set_config(config: Config):
    """Set the global configuration instance."""
    global _config
    _config = config


def init_config(config_path: Optional[str] = None) -> Config:
    """Initialize configuration from environment or file."""
    global _config
    
    if config_path and Path(config_path).exists():
        _config = Config.from_file(config_path)
    else:
        _config = Config.from_env()
    
    return _config


if __name__ == "__main__":
    # Print current configuration
    config = get_config()
    print("Current Configuration:")
    print(json.dumps(config.to_dict(), indent=2))
    
    issues = config.validate()
    if issues:
        print("\nConfiguration Issues:")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print("\nConfiguration valid!")
