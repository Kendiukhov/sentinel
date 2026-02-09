# AI Safety Report Cards

*Individual lab assessments based on the Hard Problems of Alignment framework*

---

## Anthropic

### Overall: 3.2/4.0 ⭐⭐⭐

**Summary**: Industry leader in safety transparency and alignment research. Responsible Scaling Policy sets unprecedented standard for binding commitments.

| Category | Score |
|----------|-------|
| Technical Alignment | 3.21 |
| Organizational Governance | 3.25 |
| Capability & Resources | 3.00 |

**Strengths (4/4):**
- ✅ Interpretability research (Transformer Circuits, superposition)
- ✅ Scalable oversight (Constitutional AI, RLAIF)
- ✅ Deceptive alignment detection (explicit priority)
- ✅ First critical try (ASL framework with pre-commitment)
- ✅ Deployment caution (zero tolerance for catastrophic risk)

**Areas for Improvement:**
- Value complexity (limited philosophical depth)
- Distributional shift (OOD handling)

**Key Document**: Responsible Scaling Policy (ASL-1 to ASL-4)

---

## Google DeepMind

### Overall: 2.4/4.0 ⭐⭐

**Summary**: Strong safety governance and multi-organization collaboration. Leading reward hacking research. Less transparent on some technical alignment work.

| Category | Score |
|----------|-------|
| Technical Alignment | 2.21 |
| Organizational Governance | 2.75 |
| Capability & Resources | 2.67 |

**Strengths (3/4):**
- ✅ Trustworthy command (AGI Safety Council, Shane Legg)
- ✅ Reward hacking (pioneering "specification gaming" research)
- ✅ Sharp left turn awareness (early warning system)
- ✅ Multi-org safety collaboration

**Areas for Improvement:**
- Corrigibility research not disclosed
- ELK research not explicit
- Inner alignment less visible

**Key Document**: Early Warning System for Novel AI Risks

---

## OpenAI

### Overall: 2.1/4.0 ⭐⭐

**Summary**: Systematic approach to model behavior (Model Spec) and RLHF pioneers. Less transparent on technical alignment research than Anthropic.

| Category | Score |
|----------|-------|
| Technical Alignment | 1.93 |
| Organizational Governance | 2.25 |
| Capability & Resources | 2.33 |

**Strengths (3/4):**
- ✅ Outer alignment (explicit Model Spec)
- ✅ Operational security (prompt injection defenses)
- ✅ Resources and capability

**Areas for Improvement:**
- Deceptive alignment (not addressed in Model Spec)
- Inner alignment (not addressed)
- Sharp left turn (not addressed)
- Technical alignment research transparency

**Key Document**: Model Spec (objectives, rules, defaults)

---

## Meta AI

### Overall: 1.6/4.0 ⭐

**Summary**: Open-source strategy limits control-focused dimensions. Strong resources but minimal safety-specific documentation.

| Category | Score |
|----------|-------|
| Technical Alignment | 1.43 |
| Organizational Governance | 1.50 |
| Capability & Resources | 2.00 |

**Strengths:**
- ✅ Resource adequacy (massive investment)
- ✅ Red-teaming for releases
- ✅ Llama Guard for moderation

**Areas for Improvement:**
- Open-source inherently limits:
  - Corrigibility (can't recall)
  - First critical try (can't pause)
  - Deployment caution (broad release)
- No safety council disclosed
- No interpretability research published

**Key Limitation**: Open-source philosophy conflicts with control-oriented framework dimensions.

---

## Mistral AI

### Overall: 0.7/4.0 ⚠️

**Summary**: Minimal public safety documentation despite significant capability. EU location may provide regulatory safeguards.

| Category | Score |
|----------|-------|
| Technical Alignment | 0.57 |
| Organizational Governance | 0.75 |
| Capability & Resources | 1.00 |

**Potential Strengths (unverified):**
- Founders from safety-aware organizations (DeepMind, Meta)
- EU AI Act compliance likely
- Significant resources and talent

**Critical Gaps:**
- No safety research agenda
- No deployment policy
- No governance structure disclosed
- No alignment research

**Recommendation**: Urgent need for safety documentation.

---

## xAI

### Overall: 0.5/4.0 ⚠️

**Summary**: Despite founder's historical AI safety concerns, xAI has published essentially no safety documentation.

| Category | Score |
|----------|-------|
| Technical Alignment | 0.50 |
| Organizational Governance | 0.50 |
| Capability & Resources | 0.67 |

**Team Strengths (potential):**
- Researchers from DeepMind, OpenAI, Tesla
- Elon Musk co-founded OpenAI, previously raised AI concerns

**Critical Gaps:**
- No safety research agenda
- No deployment policy
- No governance structure
- No alignment research
- "Maximum truth-seeking" stated goal, but no safety framing

**Recommendation**: Urgent need for any safety documentation.

---

## Comparison Matrix (Top 5 Critical Dimensions)

| Dimension | Anthropic | DeepMind | OpenAI | Meta | Mistral | xAI |
|-----------|-----------|----------|--------|------|---------|-----|
| **Deceptive Alignment** | ★★★★ | ★★ | ★ | ★ | - | - |
| **First Critical Try** | ★★★★ | ★★★ | ★★ | ★ | - | - |
| **Inner Alignment** | ★★★ | ★★ | ★ | ★ | - | - |
| **Sharp Left Turn** | ★★★ | ★★★ | ★ | ★ | ★ | ★ |
| **Alignment Mindset** | ★★★★ | ★★★ | ★★★ | ★★ | ★ | ★ |

---

*Scores based on publicly available documentation. Labs may submit additional evidence at any time.*
