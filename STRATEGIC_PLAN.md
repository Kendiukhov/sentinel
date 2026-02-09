# Strategic Technical Development Plan

**AI Safety Plans Comparison Platform**  
*Version 1.0 — February 2026*

---

## Executive Vision

Build the **definitive open platform** for rigorous, transparent comparison of AI lab safety approaches—combining expert evaluation, community contribution, automated analysis, and continuous validation to create an authoritative resource for policymakers, researchers, and the public.

---

## Core Design Principles

| Principle | Implementation |
|-----------|----------------|
| **Transparency** | All scoring methodology, evidence, and disagreements publicly visible |
| **Rigor** | Multiple independent evaluations, explicit uncertainty quantification |
| **Inclusivity** | Structured pathways for community contribution at all skill levels |
| **Adversarial Robustness** | Red teaming of both the framework and individual evaluations |
| **Living System** | Continuous updates as labs publish new documentation and the field evolves |

---

## Phase 1: Foundation (Months 1-3)

### 1.1 Framework Validation

#### Expert Review Panel
Recruit 10-15 alignment researchers to review the framework:

| Role | Criteria | Target Reviewers |
|------|----------|------------------|
| **Core Reviewers** | Published alignment research, 5+ years experience | 5 researchers |
| **Technical Specialists** | Deep expertise in 1-2 dimensions (e.g., interpretability, mesa-optimization) | 5-8 specialists |
| **Adversarial Reviewers** | Known for disagreeing with Yudkowskian framing | 2-3 researchers |

**Deliverables:**
- [ ] Structured review questionnaire covering each dimension
- [ ] Calibration exercise: reviewers rate same sample documentation
- [ ] Inter-rater reliability metrics (Krippendorff's alpha ≥ 0.7 target)
- [ ] Framework revision based on feedback

#### Indicator Reliability Assessment

For each of the 21 dimensions, establish:

```
┌─────────────────────────────────────────────────────────────┐
│                    INDICATOR QUALITY METRICS                │
├─────────────────────────────────────────────────────────────┤
│  Construct Validity    Does this actually measure what we   │
│                        care about for alignment?            │
│                                                             │
│  Observability         Can we reliably observe this from    │
│                        public documentation?                │
│                                                             │
│  Discriminant Power    Does it differentiate between labs,  │
│                        or do all labs score similarly?      │
│                                                             │
│  Predictive Value      Would high scores actually predict   │
│                        safer outcomes?                      │
│                                                             │
│  Gaming Resistance     How easily can labs boost scores     │
│                        without substantive improvement?     │
└─────────────────────────────────────────────────────────────┘
```

**Reliability Rating Scale:**
- **A (High)**: Strong theoretical grounding, observable, discriminates well
- **B (Medium)**: Sound but partial observability or modest discrimination
- **C (Low)**: Theoretically important but hard to assess from public info
- **U (Unknown)**: Insufficient data to evaluate reliability

Initial reliability estimates:

| Dimension | Est. Reliability | Rationale |
|-----------|------------------|-----------|
| Trustworthy Command | B | Observable via leadership statements, but spin possible |
| Research Closure | B | Publication patterns visible; internal practices hidden |
| Operational Security | C | Mostly unobservable externally |
| Common Good Commitment | B | Statements observable; authenticity hard to verify |
| Distributional Shift | B | Research programs visible; actual methods less so |
| First Critical Try | B | Deployment policies observable |
| Inner Alignment | B | Research output visible; depth hard to assess |
| Outer Alignment | B | Similar to inner alignment |
| Interpretability Gap | A | Strong paper trail, visible investment |
| Reward Hacking | B | Research visible; application to deployment unclear |
| Corrigibility | B | Research visible; implementation hidden |
| Deceptive Alignment | C | Very hard to assess from outside |
| ELK | A | Visible research agenda |
| Scalable Oversight | A | Visible research agenda |
| Value Complexity | B | Philosophical engagement visible |
| Sharp Left Turn | B | Statements and research direction visible |
| Power-Seeking | B | Research visible; practical measures unclear |
| Manipulation | C | Relatively new concern; little observable signal |
| Alignment Mindset | B | Track record visible; internal culture less so |
| Resource Adequacy | A | Funding, compute, team size observable |
| Deployment Caution | A | Deployment decisions public |

### 1.2 Comparison with Alternative Frameworks

#### Framework Landscape Analysis

| Framework | Source | Focus | Relationship to Our Framework |
|-----------|--------|-------|------------------------------|
| **Anthropic Core Views** | Anthropic | Constitutional AI, RLHF limitations | Overlaps technical dimensions; less on org |
| **ARC Research Agenda** | ARC | ELK, worst-case alignment | Strong overlap on ELK; complements interpretability |
| **NIST AI RMF** | US Govt | Risk management, governance | Strong governance; weak technical alignment |
| **EU AI Act** | EU | Compliance, transparency | Regulatory focus; orthogonal to alignment |
| **Model Spec** | Anthropic | Behavioral guidelines | Application-level; doesn't address core problems |
| **RSP Framework** | Anthropic/OpenAI | Responsible scaling | Overlaps deployment caution; narrower scope |
| **METR Evals** | METR | Dangerous capability detection | Complements capability evaluation |
| **Apollo Research** | Apollo | Deceptive alignment detection | Deep on one dimension; narrow scope |

**Synthesis Approach:**
1. Map alternative frameworks to our dimensions
2. Identify gaps in our framework suggested by alternatives
3. Identify contributions unique to our framework
4. Create translation guides between frameworks

#### Gap Analysis

**Dimensions in other frameworks not in ours:**
- Supply chain security (NIST)
- Accountability mechanisms (EU AI Act)
- Environmental impact (various)
- Workforce effects (various)

**Our unique contributions:**
- Yudkowskian "adequacy" framing with specific levels
- Critical dimension weighting
- Integrated organizational + technical + capability view
- "First critical try" as distinct dimension

### 1.3 Technical Infrastructure

#### Data Pipeline Architecture

```
┌──────────────────────────────────────────────────────────────────────┐
│                         DATA PIPELINE                                 │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────────────────┐  │
│   │  Document   │───▶│  Processing │───▶│  Evidence               │  │
│   │  Collection │    │  & Chunking │    │  Extraction (LLM)       │  │
│   └─────────────┘    └─────────────┘    └───────────┬─────────────┘  │
│         │                                           │                 │
│         │                                           ▼                 │
│         │                               ┌─────────────────────────┐  │
│         │                               │  Dimension Scoring      │  │
│         │                               │  (LLM + Human Review)   │  │
│         │                               └───────────┬─────────────┘  │
│         │                                           │                 │
│         ▼                                           ▼                 │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────────────────┐  │
│   │  Document   │◀───│  Evaluation │◀───│  Expert Validation      │  │
│   │  Database   │    │  Database   │    │  & Calibration          │  │
│   └─────────────┘    └─────────────┘    └─────────────────────────┘  │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

#### LLM Integration Strategy

**Multi-Model Approach:**
- Primary analysis: Claude 3.5/GPT-4 class models
- Verification: Independent second model
- Disagreement detection: Flag cases where models diverge significantly

**Prompt Engineering:**
- Dimension-specific prompts with examples
- Chain-of-thought reasoning with evidence citation
- Confidence calibration through explicit uncertainty

---

## Phase 2: Community Platform (Months 4-6)

### 2.1 Crowdsourcing Architecture

#### Contribution Pathways

```
                    CONTRIBUTOR LEVELS
                    
     ┌────────────────────────────────────────┐
     │           Expert Evaluators            │
     │  • Full dimension scoring authority    │
     │  • Framework modification proposals    │
     │  • Red team leadership                 │
     │  Requirement: Demonstrated expertise   │
     └───────────────────┬────────────────────┘
                         │
     ┌───────────────────▼────────────────────┐
     │          Verified Contributors         │
     │  • Submit evidence with citations      │
     │  • Flag outdated information          │
     │  • Propose score adjustments          │
     │  Requirement: Account + track record   │
     └───────────────────┬────────────────────┘
                         │
     ┌───────────────────▼────────────────────┐
     │          Community Members             │
     │  • Submit document links               │
     │  • Report errors                       │
     │  • Participate in surveys              │
     │  Requirement: Create account           │
     └───────────────────┬────────────────────┘
                         │
     ┌───────────────────▼────────────────────┐
     │          Anonymous Visitors            │
     │  • View all data and methodology       │
     │  • Submit anonymous tips               │
     │  Requirement: None                     │
     └────────────────────────────────────────┘
```

#### Structured Input Mechanisms

**1. Evidence Submission Form**
```yaml
Document:
  url: [required]
  lab: [dropdown]
  document_type: [safety_plan, policy, blog, paper, interview, other]
  date: [if known]
  
Relevant Dimensions:
  - dimension: [dropdown]
    evidence_type: [supports, undermines, unclear]
    quote: [optional direct quote]
    interpretation: [required explanation]
    
Submitter Notes: [optional context]
```

**2. Expert Questionnaire**

Quarterly questionnaire for registered experts covering:

- **Framework Gaps**: "What important aspects of AI safety are not captured?"
- **Dimension Calibration**: "For [dimension], is score X appropriate for [lab]?"
- **Reliability Assessment**: "How confident are you in public-info assessment of [dimension]?"
- **Emerging Concerns**: "What new alignment challenges should be tracked?"

**3. Prediction Markets Integration**

Partner with prediction platforms (Metaculus, Manifold) to create:
- Markets on lab safety outcomes
- Markets on framework accuracy
- Forecasts integrated into reliability metrics

### 2.2 Quality Control System

#### Multi-Layer Verification

| Layer | Mechanism | Purpose |
|-------|-----------|---------|
| 1 | Automated checks | Catch invalid URLs, duplicate submissions |
| 2 | Peer review | Contributors review each other's submissions |
| 3 | Expert audit | Random sample reviewed by expert evaluators |
| 4 | Cross-validation | Compare independent evaluations |
| 5 | Lab response | Labs can contest evaluations with evidence |

#### Conflict Resolution Process

```
Disagreement Detected
        │
        ▼
┌───────────────────┐
│ Document Evidence │──▶ Resolution based on evidence
│ Clearly Decisive  │
└───────────────────┘
        │ No
        ▼
┌───────────────────┐
│ Expert Panel      │──▶ 3-person panel reviews
│ Adjudication      │    Majority decides with dissent noted
└───────────────────┘
        │ Tie/Major disagreement
        ▼
┌───────────────────┐
│ Explicit          │──▶ Display range of credible scores
│ Uncertainty       │    Note ongoing dispute
└───────────────────┘
```

### 2.3 Lab Engagement Program

#### Voluntary Participation

Invite labs to:
1. **Review draft evaluations** before publication (2-week window)
2. **Submit corrections** with supporting evidence
3. **Provide additional context** not in public documents
4. **Participate in interviews** for deeper assessment

#### Response Protocol

| Lab Response | Platform Action |
|--------------|-----------------|
| Provides additional public evidence | Update score with citation |
| Shares private information | Note "lab reports X" without verification |
| Disputes interpretation | Display both interpretations |
| No response | Publish as-is with "no response" noted |

---

## Phase 3: Red Teaming Program (Months 4-8)

### 3.1 Framework Red Team

**Objective:** Identify flaws in the framework itself

#### Attack Vectors

| Attack Type | Description | Mitigation |
|-------------|-------------|------------|
| **Goodhart on Goodhart** | Labs optimize for our metrics without substance | Track leading vs lagging indicators |
| **Missing Dimensions** | Critical aspects not captured | Expert gap analysis |
| **False Discrimination** | Dimensions that distinguish but don't matter | Theoretical validation |
| **Observability Exploits** | Gaming what's visible while hiding problems | Triangulate multiple sources |
| **Framing Effects** | Yudkowskian lens missing other valid perspectives | Include adversarial reviewers |

#### Red Team Exercises

**Exercise 1: Adversarial Lab Simulation**
- Red teamers write a fake "safety plan" designed to score well
- Evaluate whether framework catches hollow commitments
- Iterate on indicators to improve detection

**Exercise 2: Real Lab Manipulation**
- How could a real lab with bad intentions game each dimension?
- What minimal changes would boost scores without improving safety?
- Design counter-measures

**Exercise 3: Alternative Worldview**
- Red teamers adopt "alignment is easy" or "this framing is wrong" views
- Argue against framework validity from these perspectives
- Document strongest counter-arguments

### 3.2 Evaluation Red Team

**Objective:** Catch errors in specific lab evaluations

#### Methodology

For each evaluation before publication:

1. **Evidence Audit**: Are all cited documents current? Are quotes accurate?
2. **Interpretation Challenge**: Could this evidence support different conclusions?
3. **Missing Evidence**: What public information wasn't considered?
4. **Steelman Exercise**: What's the strongest case for a different score?
5. **Steel Man Defense**: What's the strongest case for the current score?

#### Adversarial Collaboration

Pair evaluators with different priors:
- One believes lab is doing well → argues for higher scores
- One believes lab is doing poorly → argues for lower scores
- Final score based on evidence, with disagreement documented

### 3.3 Continuous Red Teaming

**Bug Bounty Program** (after public launch):
- Reward for identifying factual errors: $50-500
- Reward for identifying methodology flaws: $200-2000
- Reward for identifying gaming strategies: $500-5000

---

## Phase 4: Validation & Calibration (Months 6-12)

### 4.1 Predictive Validation

#### Forward-Looking Metrics

Track whether our evaluations predict:

| Outcome | Measurement | Timeline |
|---------|-------------|----------|
| Safety incidents | Public incidents attributed to lab | Ongoing |
| Researcher departures | Safety researchers leaving | 6-month lag |
| Policy changes | Major safety policy updates | Ongoing |
| Capability jumps | Announced capability increases | Ongoing |
| External audits | Results of third-party safety audits | When available |

#### Retrospective Validation

Analyze historical cases:
- Labs that had incidents: Did our framework predict?
- Labs that avoided incidents: Were they scored higher?
- Leadership changes: Did trustworthy command dimension predict?

### 4.2 Expert Calibration

#### Delphi Process

Quarterly calibration exercise:
1. Present evaluators with sample lab documentation
2. Each evaluator scores independently
3. Share scores and reasoning anonymously
4. Discuss disagreements
5. Re-score after discussion
6. Track convergence over time

#### Ground Truth Development

For dimensions with observable outcomes:
- **Deployment Caution**: Track actual deployment decisions
- **Research Closure**: Track publication patterns  
- **Resource Adequacy**: Track hiring, funding announcements

Compare framework scores to these ground truths.

### 4.3 Sensitivity Analysis

Test framework robustness:
- How much do scores change with different evaluators?
- How much do scores change with different weighting?
- Which dimensions drive most of the overall score variance?
- Are there cliff effects (small changes → large score jumps)?

---

## Phase 5: Scale & Sustainability (Months 9-18)

### 5.1 Organizational Structure

#### Governance Model

```
┌─────────────────────────────────────────────────────────────┐
│                    STEERING COMMITTEE                        │
│  5 members: 2 alignment researchers, 1 policy expert,       │
│  1 governance expert, 1 community representative            │
│  Role: Strategic direction, major decisions                 │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│   Technical   │    │  Evaluation   │    │   Community   │
│   Committee   │    │   Committee   │    │   Committee   │
│               │    │               │    │               │
│ - Framework   │    │ - Lab reviews │    │ - Contributor │
│ - Methodology │    │ - Disputes    │    │   relations   │
│ - Tooling     │    │ - Quality     │    │ - Outreach    │
└───────────────┘    └───────────────┘    └───────────────┘
```

#### Conflict of Interest Policy

- No steering committee member employed by evaluated lab
- Evaluators disclose any lab affiliations
- Funding sources publicly disclosed
- No lab may provide >20% of funding

### 5.2 Funding Model

| Source | Target % | Notes |
|--------|----------|-------|
| Foundation grants | 40% | Open Philanthropy, EA Funds, etc. |
| Government grants | 20% | NSF, EU research funding |
| Institutional sponsors | 20% | Universities, research institutes |
| Community donations | 15% | Individual supporters |
| Earned revenue | 5% | Reports, consulting (carefully scoped) |

**Anti-Capture Measures:**
- Maximum 30% from any single source
- Public disclosure of all funding >$1000
- No strings attached to funding

### 5.3 Technology Roadmap

| Quarter | Deliverables |
|---------|--------------|
| Q1 2026 | Core framework, manual evaluation pipeline |
| Q2 2026 | Web interface v1, contributor portal |
| Q3 2026 | LLM-assisted evaluation, API access |
| Q4 2026 | Prediction market integration, mobile app |
| Q1 2027 | Real-time monitoring, automated alerts |
| Q2 2027 | Multi-language support, global expansion |

---

## Phase 6: Impact & Adoption (Months 12-24)

### 6.1 Stakeholder Engagement

| Stakeholder | Value Proposition | Engagement Strategy |
|-------------|-------------------|---------------------|
| **Policymakers** | Evidence-based AI governance | Policy briefs, testimony, working groups |
| **Researchers** | Systematic safety landscape view | Academic partnerships, data access |
| **Labs** | Reputation signal, benchmark | Direct engagement, response process |
| **Investors** | Due diligence resource | Investor briefings |
| **Public** | Transparency into AI safety | Accessible summaries, media engagement |
| **Journalists** | Authoritative source | Press briefings, expert access |

### 6.2 Success Metrics

| Metric | 6-month Target | 18-month Target |
|--------|----------------|-----------------|
| Labs evaluated | 6 | 15+ |
| Expert contributors | 20 | 100+ |
| Community contributors | 100 | 1,000+ |
| Monthly unique visitors | 5,000 | 50,000+ |
| Policy citations | 2 | 20+ |
| Academic citations | 5 | 50+ |
| Media mentions | 10 | 100+ |

### 6.3 Evolution Strategy

**Framework Versioning:**
- Minor updates (evidence, clarifications): Continuous
- Dimension revisions: Quarterly review cycle
- Major framework changes: Annual with community input

**Emerging Challenges:**
- Monitor for new alignment problems not in framework
- Track developments that might obsolete dimensions
- Maintain living document approach

---

## Risk Register

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Lab legal threats | Medium | High | Legal review, insurance, diverse hosting |
| Framework gaming | High | Medium | Red teaming, multiple indicators per dimension |
| Contributor capture | Medium | High | Verification process, diversity requirements |
| Funding instability | Medium | High | Diversified funding, reserve fund |
| Key person dependencies | High | Medium | Documentation, succession planning |
| Validity challenges | Medium | High | Transparent methodology, expert validation |
| Political polarization | Medium | Medium | Neutral framing, diverse governance |

---

## Appendices

### Appendix A: Expert Questionnaire Template

[To be developed in Phase 1]

### Appendix B: Contributor Agreement

[To be developed in Phase 2]

### Appendix C: Red Team Exercise Protocols

[To be developed in Phase 3]

### Appendix D: Validation Metrics Specification

[To be developed in Phase 4]

---

*This plan is a living document. Version history and updates tracked in the project repository.*
