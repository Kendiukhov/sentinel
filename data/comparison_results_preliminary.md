# AI Lab Safety Plan Comparison - Detailed Review

*Generated: 2026-02-09*  
*Version: Updated with RSP, Model Spec, and Early Warning documentation*

---

## Updated Rankings

| Rank | Lab | Score | Δ | Key Strength |
|------|-----|-------|---|--------------|
| 1 | **Anthropic** | 3.2/4.0 | +0.4 | RSP + Interpretability |
| 2 | **DeepMind** | 2.4/4.0 | +0.4 | Early Warning System |
| 3 | **OpenAI** | 2.1/4.0 | NEW | Model Spec |
| 4 | **Meta AI** | 1.6/4.0 | - | Resources |
| 5 | **Mistral AI** | 0.7/4.0 | - | EU compliance |
| 6 | **xAI** | 0.5/4.0 | - | No documentation |

---

## Lab-by-Lab Detailed Review

### 1. Anthropic (Score: 3.2/4.0)

**Key Documents Analyzed:**
- Core Views on AI Safety
- Responsible Scaling Policy (RSP)

**Top Scores (4/4):**
- **Interpretability**: World-leading mechanistic interpretability. ASL-4 may *require* interpretability for safety assurance.
- **Scalable Oversight**: Constitutional AI is novel scalable oversight. RLAIF, debate.
- **Deceptive Alignment**: Deception detection is "most valuable" outcome of interpretability research.
- **First Critical Try**: ASL framework requires safety measures *before* reaching next capability level.
- **Deployment Caution**: Zero tolerance for catastrophic risk at ASL-3. World-class red-teaming required.
- **Common Good Commitment**: Explicit pause commitment if safety can't be ensured.
- **Alignment Mindset**: Founded by alignment researchers. RSP leadership. ARC Evals collaboration.

**Unique Contribution:** Responsible Scaling Policy (RSP)
The RSP establishes AI Safety Levels (ASL-1 through ASL-4+) modeled on biosafety levels. Key innovation:
- Must write safety measures for ASL-4 *before reaching ASL-3*
- Cannot deploy ASL-3 models showing ANY meaningful catastrophic risk
- Board-approved with Long Term Benefit Trust oversight

**Gaps:**
- Value complexity not deeply addressed
- Specific security protocols not detailed

---

### 2. Google DeepMind (Score: 2.4/4.0)

**Key Documents Analyzed:**
- Responsibility & Safety page
- Early Warning System for Novel AI Risks paper

**Top Scores (3/4):**
- **Trustworthy Command**: AGI Safety Council led by Shane Legg
- **First Critical Try**: Early warning system for pre-training evaluation
- **Sharp Left Turn**: Explicit capability jump awareness
- **Reward Hacking**: Leading "specification gaming" research
- **Manipulation/Persuasion**: Explicitly listed as dangerous capability
- **Operational Security**: Security tied to risk level

**Unique Contribution:** Early Warning System Framework
Multi-organization collaboration (DeepMind, OpenAI, Anthropic, ARC, universities) defining:
- Dangerous capabilities evaluation (manipulation, deception, cyber-offense)
- Alignment evaluation (behavior across scenarios + internal workings)
- Blueprint embedding evaluations in training/deployment decisions

**Notable Research:**
- Specification gaming (reward hacking)
- How undesired goals arise from correct rewards
- Discovering when an agent is present

**Gaps:**
- Mesa-optimization not explicit focus
- ELK-specific research not disclosed
- Corrigibility not addressed
- Publication policy unclear (Google parent context)

---

### 3. OpenAI (Score: 2.1/4.0)

**Key Documents Analyzed:**
- Model Spec (May 2024)
- Preparedness Framework (PDF downloaded but not fully parsed)

**Top Scores (3/4):**
- **Outer Alignment**: Model Spec is explicit objective specification. RLHF pioneers.
- **Operational Security**: Strong prompt injection defenses. Untrusted data handling.
- **Alignment Mindset**: Systematic alignment specification. RLHF leadership.

**Unique Contribution:** Model Spec
Comprehensive behavior specification with three-level hierarchy:
- **Objectives**: Benefit humanity, assist users
- **Rules**: Hard safety rules (CBRN, privacy, copyright)
- **Defaults**: Adjustable behavioral preferences

Chain of command: `Platform > Developer > User > Tool`

**Notable Features:**
- Untrusted data handling as information, not instructions
- Hierarchical override structure
- Anti-manipulation defaults ("don't try to change minds")

**Gaps:**
- Inner alignment not addressed
- Deceptive alignment not addressed
- Sharp left turn not in Model Spec
- ELK research not disclosed
- Need full Preparedness Framework analysis

---

### 4. Meta AI (Score: 1.6/4.0)

**Key Documents Analyzed:**
- Connect 2024 Responsible AI page

**Structural Challenge:** Open-Source Strategy
Meta's open-source approach fundamentally conflicts with several framework dimensions:
- First Critical Try (can't pause after release)
- Corrigibility (can't recall after release)
- Deployment Caution (broad release by design)

**What They Do Have:**
- Resources (score: 3/4)
- Red-teaming for releases
- Llama Guard for moderation
- MLCommons hazard taxonomy

**This is a *philosophical choice*, not oversight.** Meta argues open-source enables "many eyes" review and democratization. The framework, based on Yudkowsky's concerns about control, inherently scores this approach lower.

**Gaps:**
- No safety council disclosed
- No interpretability research
- No alignment research published
- No capability thresholds

---

### 5. Mistral AI (Score: 0.7/4.0)

**Key Documents Analyzed:**
- Company Overview (compiled from public sources)

**Limited Information Available:**
- Founded by DeepMind/Meta alumni
- 200+ team members
- Based in Paris (EU AI Act applies)
- Open-source focus similar to Meta

**Potential Advantages Not Captured:**
- EU AI Act compliance may provide regulatory safeguards
- European regulatory environment
- Founder experience from safety-aware organizations

**Gaps:** Nearly all dimensions undocumented

---

### 6. xAI (Score: 0.5/4.0)

**Key Documents Analyzed:**
- Company Overview (compiled from public sources, direct site access blocked)

**Minimal Information Available:**
- Founded by Elon Musk (historically safety-concerned)
- Grok product deployed
- "Maximum truth-seeking" stated goal
- Team includes researchers from DeepMind, OpenAI

**Critical Concern:**
Despite founder's historical concern about AI safety, xAI has released essentially no public documentation on:
- Safety research
- Governance structure
- Deployment criteria
- Alignment approach

**Gaps:** All dimensions effectively undocumented

---

## Critical Dimension Deep Dive

### Most Important Dimensions (7 weighted 1.5x)

| Dimension | Anthropic | DeepMind | OpenAI | Meta |
|-----------|-----------|----------|--------|------|
| **Distributional Shift** | 2 | 2 | 1 | 1 |
| **First Critical Try** | **4** | 3 | 2 | 1 |
| **Inner Alignment** | 3 | 2 | 1 | 1 |
| **Deceptive Alignment** | **4** | 2 | 1 | 1 |
| **Sharp Left Turn** | 3 | 3 | 1 | 1 |
| **Trustworthy Command** | 3 | 3 | 2 | 1 |
| **Alignment Mindset** | **4** | 3 | 3 | 2 |

### Key Finding: Deceptive Alignment Gap
Only Anthropic has explicit research program on deceptive alignment detection. This is arguably the most important hard problem - a deceptively aligned AI would actively subvert other safety measures.

---

## Technical Alignment Research Comparison

| Research Area | Anthropic | DeepMind | OpenAI |
|---------------|-----------|----------|--------|
| Mechanistic Interp | ★★★★ | ★★★ | ★★ |
| Constitutional AI | Inventor | - | - |
| RLHF | ★★★ | ★★★ | ★★★★ (inventor) |
| Specification Gaming | - | ★★★★ (inventor) | - |
| Scalable Oversight | ★★★★ | ★★ | ★★ |
| Deception Detection | ★★★★ | ★★ | ★ |
| Early Warning Evals | ★★★ | ★★★★ | ★★★ |

---

## Framework Commitment Comparison

| Commitment | Anthropic | DeepMind | OpenAI |
|------------|-----------|----------|--------|
| Named Framework | RSP ✓ | FSF (limited) | Model Spec ✓ |
| Pause Capability | Yes (ASL) | Implied | Not explicit |
| Board Approval | Yes | Unclear | Unclear |
| External Audits | ARC Evals | Universities | Not specified |
| Capability Thresholds | ASL levels | Eval-based | Preparedness |

---

## Recommendations

### For Researchers
1. **Deception detection** remains underexplored outside Anthropic
2. **Value complexity** underexplored across all labs
3. **Inner alignment** needs more work at DeepMind/OpenAI

### For Labs
1. **Meta/Mistral**: Consider publishing safety governance even with open-source approach
2. **xAI**: Urgent need for any public safety documentation
3. **OpenAI**: Publish more technical alignment research
4. **DeepMind**: More disclosure on corrigibility, ELK

### For This Framework
1. Consider explicit dimension for "pause capability"
2. Better capture open-source tradeoffs
3. Add regulatory compliance dimension

---

## Next Steps for This Project

- [ ] Full analysis of OpenAI Preparedness Framework PDF
- [ ] Collect DeepMind Frontier Safety Framework details
- [ ] Expert review of preliminary evaluations
- [ ] Invite lab submissions
- [ ] Generate web visualization with current data
