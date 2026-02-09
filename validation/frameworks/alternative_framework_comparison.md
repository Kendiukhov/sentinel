# Alternative Framework Comparison

A systematic mapping between the Hard Problems of Alignment Framework and other major AI safety/governance frameworks.

---

## Overview

This document maps our 21 dimensions to equivalent concepts in:
1. **NIST AI Risk Management Framework (AI RMF 1.0)**
2. **EU AI Act** 
3. **Anthropic Responsible Scaling Policy (RSP)**
4. **OpenAI Preparedness Framework**
5. **Google DeepMind Operating Principles**

---

## Mapping Summary

### Legend
- ✅ **Strong overlap**: Framework explicitly addresses this dimension
- 🔶 **Partial overlap**: Framework touches on this but not centrally
- ❌ **Gap**: Framework does not address this dimension
- ➕ **Unique to us**: We address something others don't
- ➖ **Gap in ours**: Other framework covers something we don't

---

## 1. NIST AI Risk Management Framework 1.0

NIST AI RMF organizes around: **GOVERN**, **MAP**, **MEASURE**, **MANAGE**

### Mapping Table

| Our Dimension | NIST Equivalent | Coverage | Notes |
|---------------|-----------------|----------|-------|
| **Trustworthy Command** | GOVERN 1.1, 1.2 (Accountability) | 🔶 Partial | NIST focuses on governance structure but not on alignment-specific competence |
| **Research Closure** | GOVERN 6.1 (Third-party management) | 🔶 Partial | NIST addresses data/model sharing but not differential publication |
| **Operational Security** | GOVERN 6 (Security practices) | ✅ Strong | Good overlap on standard infosec |
| **Common Good Commitment** | N/A | ❌ Gap | NIST focuses on organizational benefit, not global existential benefit |
| **Distributional Shift** | MAP 1.5 (Context awareness) | 🔶 Partial | NIST discusses context but not alignment-specific generalization |
| **First Critical Try** | MANAGE 2.4 (Incident response) | 🔶 Partial | NIST assumes iteration is possible; irreversibility not central |
| **Inner Alignment** | N/A | ❌ Gap | Concept not present in NIST |
| **Outer Alignment** | MAP 2.2 (Targeted objectives) | 🔶 Partial | NIST discusses objective specification but not alignment failure modes |
| **Interpretability Gap** | MEASURE 2.6 (Understandability) | ✅ Strong | NIST emphasizes explainability |
| **Reward Hacking** | MAP 1.6 (Potential misuse) | 🔶 Partial | Framed as misuse rather than emergent behavior |
| **Corrigibility** | MANAGE 1.3 (System controls) | 🔶 Partial | NIST has control mechanisms but not corrigibility theory |
| **Deceptive Alignment** | N/A | ❌ Gap | Concept not present in NIST |
| **ELK** | N/A | ❌ Gap | Concept not present in NIST |
| **Scalable Oversight** | GOVERN 2 (Oversight) | 🔶 Partial | Human oversight assumed feasible at all scales |
| **Value Complexity** | MAP 2.1 (Value alignment) | 🔶 Partial | Generic value alignment language |
| **Sharp Left Turn** | N/A | ❌ Gap | Emergent capability jumps not addressed |
| **Power-Seeking** | N/A | ❌ Gap | Concept not present in NIST |
| **Manipulation** | MAP 1.6 (Manipulation potential) | 🔶 Partial | Mentioned but not central |
| **Alignment Mindset** | GOVERN 3 (Workforce competence) | 🔶 Partial | General competence, not alignment-specific mindset |
| **Resource Adequacy** | GOVERN 4 (Resources) | ✅ Strong | Good overlap on organizational resources |
| **Deployment Caution** | MANAGE 4 (Deployment decisions) | 🔶 Partial | Risk-based deployment but not existential-risk focused |

### Gaps in NIST Relative to Our Framework
- No treatment of mesa-optimization / inner alignment
- No treatment of deceptive alignment
- No concept of "first critical try" / irreversible actions
- No power-seeking / instrumental convergence
- No sharp left turn / capability jumps
- Limited existential risk framing

### Gaps in Our Framework Relative to NIST
- Less emphasis on organizational governance processes
- Less detail on documentation requirements
- Less on third-party risk management
- Less on regulatory compliance mechanisms

---

## 2. EU AI Act

EU AI Act uses risk tiers: **Unacceptable**, **High-Risk**, **Limited**, **Minimal**

### Mapping Table

| Our Dimension | EU AI Act Article/Requirement | Coverage | Notes |
|---------------|-------------------------------|----------|-------|
| **Trustworthy Command** | Art. 17 (Quality management) | 🔶 Partial | Management systems required for high-risk AI |
| **Research Closure** | N/A | ❌ Gap | Regulatory focus; doesn't address publication decisions |
| **Operational Security** | Art. 15 (Security requirements) | ✅ Strong | Cybersecurity requirements for high-risk systems |
| **Common Good Commitment** | Preamble (3-5) (Fundamental rights) | 🔶 Partial | Rights-oriented but not existential risk focused |
| **Distributional Shift** | Art. 9 (Risk management), Art. 15 | 🔶 Partial | Robustness requirements but not alignment-specific |
| **First Critical Try** | Art. 14 (Human oversight) | 🔶 Partial | Assumes human intervention possible |
| **Inner Alignment** | N/A | ❌ Gap | Concept not present |
| **Outer Alignment** | Art. 10 (Data governance) | 🔶 Partial | Training data focus, not objective specification |
| **Interpretability Gap** | Art. 13 (Transparency), Art. 14 | ✅ Strong | Strong explainability requirements |
| **Reward Hacking** | N/A | ❌ Gap | Not addressed |
| **Corrigibility** | Art. 14 (Human oversight) | ✅ Strong | Strong human control requirements |
| **Deceptive Alignment** | N/A | ❌ Gap | Not conceptualized |
| **ELK** | N/A | ❌ Gap | Not addressed |
| **Scalable Oversight** | Art. 14 (Human oversight) | 🔶 Partial | Assumes human oversight is feasible |
| **Value Complexity** | Annex III (High-risk criteria) | 🔶 Partial | Use-case risk rather than value theory |
| **Sharp Left Turn** | N/A | ❌ Gap | Not addressed |
| **Power-Seeking** | N/A | ❌ Gap | Not addressed |
| **Manipulation** | Art. 5 (Prohibited practices) | ✅ Strong | Subliminal manipulation prohibited |
| **Alignment Mindset** | Art. 4 (AI literacy) | 🔶 Partial | General competence, not alignment expertise |
| **Resource Adequacy** | Art. 17 (Quality management) | 🔶 Partial | Implicit in compliance requirements |
| **Deployment Caution** | Art. 6-7 (High-risk classification) | 🔶 Partial | Risk-based but not capability-based |

### Gaps in EU AI Act Relative to Our Framework
- No mesa-optimization / deceptive alignment
- No sharp left turn / capability discontinuities  
- No existential risk framing
- Focus on current AI, not AGI
- Assumes human oversight is always feasible

### Gaps in Our Framework Relative to EU AI Act
- Less on procedural compliance requirements
- Less on documentation and record-keeping
- Less on data governance
- Less on fundamental rights framing
- No conformity assessment procedures

---

## 3. Anthropic Responsible Scaling Policy (RSP)

Anthropic RSP uses **AI Safety Levels (ASL)** from ASL-1 through ASL-4+

### Mapping Table

| Our Dimension | RSP Element | Coverage | Notes |
|---------------|-------------|----------|-------|
| **Trustworthy Command** | Governance commitments | ✅ Strong | Explicit safety-first governance |
| **Research Closure** | Model deployment restrictions | ✅ Strong | Capability restrictions baked in |
| **Operational Security** | ASL-3+ security requirements | ✅ Strong | Explicit security scaling with capability |
| **Common Good Commitment** | Company mission | ✅ Strong | Explicit existential risk framing |
| **Distributional Shift** | Capability evaluations | 🔶 Partial | Evaluations but not alignment generalization |
| **First Critical Try** | ASL thresholds | ✅ Strong | Core to RSP design - stop before dangerous |
| **Inner Alignment** | N/A | 🔶 Partial | Implicit in alignment research agenda |
| **Outer Alignment** | Constitutional AI | ✅ Strong | Explicit objective specification approach |
| **Interpretability Gap** | Interpretability research | ✅ Strong | Major research investment |
| **Reward Hacking** | RLHF research | ✅ Strong | Extensive reward modeling research |
| **Corrigibility** | N/A | 🔶 Partial | Implicit but not explicit RSP focus |
| **Deceptive Alignment** | Evaluations for deception | ✅ Strong | Explicit concern in RSP |
| **ELK** | N/A | 🔶 Partial | Related research but not RSP focus |
| **Scalable Oversight** | Constitutional AI, debate | ✅ Strong | Core research direction |
| **Value Complexity** | Constitutional approach | 🔶 Partial | Principles-based but pragmatic |
| **Sharp Left Turn** | Capability evaluations | 🔶 Partial | Evaluations but not discontinuity-focused |
| **Power-Seeking** | "No autonomous actions" | 🔶 Partial | Constraints but not theoretical treatment |
| **Manipulation** | Evaluations | ✅ Strong | Explicit persuasion evaluation |
| **Alignment Mindset** | Research team composition | ✅ Strong | Strong alignment research pedigree |
| **Resource Adequacy** | Funding, compute | ✅ Strong | Well-resourced |
| **Deployment Caution** | ASL gating | ✅ Strong | Core mechanism |

### Assessment
Anthropic RSP has **strongest overlap** with our framework of any alternative.

### Unique Anthropic contributions not in our framework
- ASL level structure
- Specific capability thresholds (CBRN, cyber)
- "If-then" commitment structure

---

## 4. OpenAI Preparedness Framework

OpenAI Preparedness uses risk categories: **Cybersecurity**, **CBRN**, **Persuasion**, **Model Autonomy**

### Mapping Table

| Our Dimension | Preparedness Element | Coverage | Notes |
|---------------|---------------------|----------|-------|
| **Trustworthy Command** | Safety Advisory Group | 🔶 Partial | Advisory, not binding |
| **Research Closure** | N/A | ❌ Gap | OpenAI more open historically |
| **Operational Security** | Cybersecurity track | ✅ Strong | Explicit evaluation track |
| **Common Good Commitment** | Charter | 🔶 Partial | Broad statements |
| **Distributional Shift** | Evaluation methodology | 🔶 Partial | Pre-deployment evals |
| **First Critical Try** | Risk thresholds | ✅ Strong | "High" risk = don't deploy |
| **Inner Alignment** | N/A | ❌ Gap | Not explicit focus |
| **Outer Alignment** | N/A | 🔶 Partial | RLHF assumed |
| **Interpretability Gap** | Superalignment team | 🔶 Partial | Team exists but framework doesn't emphasize |
| **Reward Hacking** | N/A | 🔶 Partial | Implicit in RLHF work |
| **Corrigibility** | N/A | ❌ Gap | Not framework focus |
| **Deceptive Alignment** | N/A | 🔶 Partial | Mentioned but not central |
| **ELK** | N/A | ❌ Gap | Not framework focus |
| **Scalable Oversight** | Superalignment | 🔶 Partial | Team mission but not in framework |
| **Value Complexity** | N/A | ❌ Gap | Not addressed |
| **Sharp Left Turn** | N/A | 🔶 Partial | Capability evals but not discontinuity focus |
| **Power-Seeking** | Model Autonomy track | ✅ Strong | Explicit evaluation category |
| **Manipulation** | Persuasion track | ✅ Strong | Explicit evaluation category |
| **Alignment Mindset** | Superalignment team | 🔶 Partial | Team exists |
| **Resource Adequacy** | Resources | ✅ Strong | Most resources in field |
| **Deployment Caution** | Risk levels | ✅ Strong | Framework gating mechanism |

### Gaps in OpenAI Preparedness
- Less theoretical grounding in alignment problems
- Focus on specific risks (CBRN, cyber) vs general alignment
- Advisory structure weaker than binding commitments

---

## 5. Synthesis: Cross-Framework Coverage

### Which dimensions have the best external validation?

| Dimension | NIST | EU | Anthropic | OpenAI | Total Coverage |
|-----------|------|-----|-----------|--------|----------------|
| Operational Security | ✅ | ✅ | ✅ | ✅ | **High** |
| Interpretability | ✅ | ✅ | ✅ | 🔶 | **High** |
| Deployment Caution | 🔶 | 🔶 | ✅ | ✅ | **High** |
| Manipulation | 🔶 | ✅ | ✅ | ✅ | **High** |
| Corrigibility/Oversight | 🔶 | ✅ | 🔶 | ❌ | **Medium** |
| Resource Adequacy | ✅ | 🔶 | ✅ | ✅ | **High** |
| First Critical Try | 🔶 | 🔶 | ✅ | ✅ | **High** |
| Outer Alignment | 🔶 | 🔶 | ✅ | 🔶 | **Medium** |
| **Inner Alignment** | ❌ | ❌ | 🔶 | ❌ | **Low - Unique** |
| **Deceptive Alignment** | ❌ | ❌ | ✅ | 🔶 | **Low - Unique** |
| **Sharp Left Turn** | ❌ | ❌ | 🔶 | 🔶 | **Low - Unique** |
| **ELK** | ❌ | ❌ | 🔶 | ❌ | **Low - Unique** |
| **Power-Seeking** | ❌ | ❌ | 🔶 | ✅ | **Low - Unique** |

### Our Unique Contributions
The following dimensions are **poorly covered by existing frameworks** and represent our unique contribution:

1. **Inner Alignment / Mesa-optimization** — Only Anthropic implicitly addresses
2. **Deceptive Alignment** — Only Anthropic explicitly addresses
3. **Sharp Left Turn** — Novel framing from Yudkowsky
4. **ELK** — ARC-originated, not in operational frameworks
5. **Value Complexity / Fragility** — Philosophical depth lacking elsewhere

### Dimensions We Should Borrow

| From Framework | Addition | Rationale |
|----------------|----------|-----------|
| EU AI Act | Procedural compliance mechanisms | Operationalizes governance |
| NIST | Documentation requirements | Enables verification |
| Anthropic RSP | ASL-style capability thresholds | Concrete decision criteria |
| OpenAI | CBRN/Cyber specific tracks | Domain-specific risk |
| Multiple | Conformity assessment | Third-party verification |

---

## Recommendations

### 1. Additions to Our Framework

Consider adding dimensions or sub-dimensions for:
- **Capability Evaluation Methodology** — How systematically do they evaluate dangerous capabilities?
- **Third-Party Audit Openness** — Willingness to external verification
- **Incident Disclosure** — Transparency about failures

### 2. Framework Translation Guides

Create translation tables helping users map:
- Our dimensions → NIST requirements
- Our dimensions → EU AI Act compliance
- Our scores → RSP-style commitments

### 3. Integration Strategy

For organizations needing multiple frameworks:
- Use our framework for alignment-specific depth
- Map to NIST/EU for regulatory compliance
- Reference RSP for specific commitment structures

---

## Appendix: Framework Sources

| Framework | Source | Version |
|-----------|--------|---------|
| NIST AI RMF | [nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework) | 1.0 (Jan 2023) |
| EU AI Act | [EUR-Lex](https://eur-lex.europa.eu) | Final text (2024) |
| Anthropic RSP | [anthropic.com/index/responsible-scaling-policy](https://www.anthropic.com/index/responsible-scaling-policy) | v1.0 (Sep 2023) |
| OpenAI Preparedness | [openai.com/safety/preparedness](https://openai.com/safety/preparedness) | Dec 2023 |
| DeepMind Principles | [deepmind.google/about/operating-principles](https://deepmind.google/about) | Current |
