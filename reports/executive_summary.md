# AI Safety Plans Comparison
## Executive Summary

**February 2026 | Preliminary Assessment**

---

### Overview

This report presents a systematic comparison of AI lab safety approaches using the **Hard Problems of Alignment** framework — 21 dimensions derived from alignment research literature. Six major AI labs were evaluated based on publicly available documentation.

> **Caveat**: Scores reflect *documented public practices*. Labs may have internal safety work not captured here.

---

### Key Findings

#### 1. Significant Disparity in Safety Documentation

| Tier | Labs | Score Range |
|------|------|-------------|
| **Leading** | Anthropic | 3.2/4.0 |
| **Developing** | DeepMind, OpenAI | 2.1-2.4/4.0 |
| **Limited** | Meta AI | 1.6/4.0 |
| **Minimal** | Mistral, xAI | 0.5-0.7/4.0 |

The gap between the top and bottom labs is **2.7 points** — suggesting vastly different approaches to safety transparency.

#### 2. Critical Gap: Deceptive Alignment

**Only Anthropic has explicit research on detecting deceptive alignment** — arguably the most important challenge since a deceptively aligned AI would actively subvert other safety measures.

| Lab | Deception Detection Score |
|-----|---------------------------|
| Anthropic | 4/4 (explicit research priority) |
| DeepMind | 2/4 (acknowledged as capability concern) |
| OpenAI | 1/4 (not addressed in Model Spec) |
| Others | 0-1/4 |

#### 3. Anthropic's RSP Sets Industry Standard

Anthropic's **Responsible Scaling Policy** introduces unprecedented commitments:
- **Pause capability**: Will halt training if safety insufficient
- **Pre-commitment**: Must develop ASL-4 safeguards before reaching ASL-3
- **Board oversight**: Changes require Long Term Benefit Trust consultation

No other lab has published equivalent binding commitments.

#### 4. Open-Source Strategy Limits Control

Meta and Mistral's open-source approach creates inherent tension with control-oriented dimensions:
- Cannot pause after model release
- Cannot recall deployed models  
- Limited ability to enforce usage policies

This is a *strategic choice*, not necessarily a flaw — but the framework, based on Yudkowskian concerns about control, scores it lower.

---

### Dimension Rankings

#### Top Performers by Category

| Category | Leader | Score | Key Strength |
|----------|--------|-------|--------------|
| **Technical Alignment** | Anthropic | 3.21 | Constitutional AI, Interpretability |
| **Organizational Governance** | Anthropic | 3.25 | RSP, Board oversight |
| **Capability & Resources** | DeepMind | 2.67 | AGI Safety Council, Resources |

#### Critical Dimensions (weighted 1.5x)

| Dimension | Leader | Score | Industry Gap |
|-----------|--------|-------|--------------|
| **Deceptive Alignment** | Anthropic | 4 | Severe (only one lab researching) |
| **First Critical Try** | Anthropic | 4 | Moderate (ASL/Preparedness frameworks exist) |
| **Inner Alignment** | Anthropic | 3 | Significant |
| **Sharp Left Turn** | Anthropic, DeepMind | 3 | Moderate |
| **Alignment Mindset** | Anthropic | 4 | Moderate |

---

### Recommendations

#### For Policymakers
1. **Require published safety frameworks** comparable to Anthropic's RSP
2. **Mandate pre-deployment safety evaluations** with capability thresholds
3. Consider **differential treatment** for labs with demonstrated safety practices

#### For Researchers
1. **Deceptive alignment detection** is critically under-resourced outside Anthropic
2. **Value complexity** (understanding human values) underexplored across all labs
3. **Corrigibility** research has few public champions

#### For Labs
1. **xAI and Mistral**: Urgent need for any public safety documentation
2. **OpenAI**: Increase technical alignment research transparency
3. **DeepMind**: Publish more on ELK, corrigibility research
4. **Meta**: Consider safety implications unique to open-source models

---

### Methodology Summary

- **Framework**: 21 dimensions across 3 categories, based on Yudkowsky's alignment writings
- **Scoring**: 0-4 scale (Absent → Excellent)
- **Critical weighting**: 7 dimensions weighted 1.5x due to importance
- **Sources**: Public documents, research publications, policy statements

Full methodology: [FRAMEWORK.md](file:///e:/Code/Safety%20plans%20comparison/framework/FRAMEWORK.md)

---

### Limitations

1. **Public information only**: Internal practices may differ
2. **Documentation ≠ Implementation**: Good documents don't guarantee good practices
3. **Yudkowskian framing**: Other valid perspectives on alignment exist
4. **Point-in-time snapshot**: Labs' practices evolve

---

### Next Steps

1. **Expert review**: Calibrate scores with alignment researchers
2. **Lab engagement**: Invite labs to respond to preliminary evaluations
3. **Expand coverage**: Add emerging labs (Cohere, Stability, etc.)
4. **Track changes**: Monitor labs' documented practices over time

---

**Contact**: [Project lead contact info]

**Full Report**: [comparison_results_preliminary.md](file:///e:/Code/Safety%20plans%20comparison/data/comparison_results_preliminary.md)

**Contribute**: [contribute.html](file:///e:/Code/Safety%20plans%20comparison/web/contribute.html)
