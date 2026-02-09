# Sentinel: AI Safety Plans Comparison

A comprehensive framework for evaluating and comparing AI safety plans across major AI labs, based on Yudkowsky's "Hard Problems of Alignment."

## Overview

Sentinel evaluates AI labs across 21 dimensions organized into 3 categories:
- **Technical Alignment** (11 dimensions)
- **Organizational Governance** (7 dimensions)  
- **Capability & Resources** (3 dimensions)

## Current Rankings (10 Labs)

| Rank | Lab | Score |
|------|-----|-------|
| 1 | Anthropic | 3.20 |
| 2 | Google DeepMind | 2.40 |
| 3 | OpenAI | 2.10 |
| 4 | Cohere | 1.80 |
| 5 | AI21 Labs | 1.70 |
| 6 | Meta AI | 1.60 |
| 7 | Stability AI | 1.50 |
| 8 | Inflection AI | 1.20 |
| 9 | Mistral AI | 0.70 |
| 10 | xAI | 0.50 |

*Average: 1.67 / 4.0*

## Quick Start

```bash
# CLI Usage
cd src
py -3 cli.py info              # System status
py -3 cli.py compare           # Generate rankings
py -3 cli.py export json       # Export data

# API Server
py -3 -m pip install fastapi uvicorn
py -3 api.py
# Access docs at http://localhost:8000/docs

# Run Tests
py -3 -m pip install pytest
py -3 -m pytest tests/ -v
```

## Project Structure

```
├── framework/           # 21-dimension evaluation framework
│   ├── dimensions.json  # Dimension definitions
│   └── rubrics.json     # Scoring rubrics
├── data/
│   ├── labs/            # Lab documentation (10 labs)
│   └── evaluations/     # JSON evaluation files
├── src/
│   ├── cli.py           # Command-line interface
│   ├── api.py           # FastAPI REST server
│   ├── config.py        # Configuration management
│   ├── analyzer.py      # Analysis engine
│   └── comparator.py    # Comparison logic
├── tests/               # Pytest test suite
├── reports/             # Generated reports
└── web/                 # Web visualization
```

## Features

- **CLI Tool**: Unified interface for analysis, comparison, export
- **REST API**: 15+ endpoints for programmatic access
- **21-Dimension Framework**: Based on Hard Problems of Alignment
- **10 Lab Coverage**: Major AI labs evaluated
- **Multiple Export Formats**: JSON, CSV, Markdown

## Framework Dimensions

### Technical Alignment
- Distributional Shift, First Critical Try, Inner/Outer Alignment
- Interpretability, Reward Hacking, Corrigibility
- Deceptive Alignment, ELK, Scalable Oversight
- Value Complexity, Sharp Left Turn

### Organizational Governance
- Trustworthy Command, Research Closure, Operational Security
- Common Good Commitment, Power-Seeking, Manipulation/Persuasion
- Alignment Mindset

### Capability & Resources
- Resource Adequacy, Deployment Caution

## License

MIT
