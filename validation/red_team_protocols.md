# Red Team Exercise Protocols

**AI Safety Plans Comparison Platform**  
*Framework and Evaluation Red Teaming*

---

## Overview

Red teaming ensures robustness of both the framework and specific evaluations. This document defines three types of red team exercises:

1. **Framework Red Team** — Challenge the framework itself
2. **Evaluation Red Team** — Challenge specific lab evaluations
3. **Adversarial Simulation** — Simulate labs gaming the framework

---

## Exercise 1: Framework Red Team

### Objective
Identify fundamental flaws in the Hard Problems of Alignment Framework that could lead to:
- Missing important safety considerations
- Distinguishing labs on irrelevant criteria
- Being gamed by sophisticated actors

### Participants
- **Red Team Lead**: Experienced alignment researcher
- **Red Teamers**: 3-5 researchers, ideally with diverse perspectives
- **Framework Maintainers**: Observe and document

### Protocol

#### Phase 1: Independent Analysis (2-3 hours each)

Each red teamer independently analyzes the framework:

```yaml
Analysis Template:

1. Missing Dimensions
   - What important alignment problems are not captured?
   - What failure modes could occur without being detected?
   - What aspects of organizational safety are overlooked?

2. False Discrimination  
   - Which dimensions might distinguish between labs without 
     predicting actual safety outcomes?
   - Which scores might be high for dangerous labs?

3. Gaming Vectors
   - How could a sophisticated lab appear safe without 
     substantive improvement?
   - Which dimensions are most vulnerable to Goodharting?
   - What cheap signals could substitute for genuine safety?

4. Framing Biases
   - Does the Yudkowskian framing exclude valid perspectives?
   - Would a lab with different but valid safety approaches 
     score poorly?
   - What implicit assumptions might be wrong?

5. Observability Gaps
   - Which dimensions claim observability but aren't really?
   - Where does public information systematically mislead?
```

#### Phase 2: Structured Attack (Group Session, 3 hours)

Red teamers present strongest attacks. Structure:

| Attack Type | Description | Time |
|-------------|-------------|------|
| **Dimension attack** | Argue a specific dimension should be removed/changed | 15 min each |
| **Gaming attack** | Present a fake "safety plan" designed to score well | 30 min |
| **Worldview attack** | Argue from alternative alignment perspective | 20 min each |
| **Synthesis** | Discuss which attacks are most concerning | 30 min |

#### Phase 3: Defense and Resolution (2 hours)

Framework maintainers respond:

1. **Acknowledge valid attacks** — Document for framework update
2. **Defend against invalid attacks** — Explain why framework is robust
3. **Propose mitigations** — For valid attacks that can be addressed
4. **Document unresolved concerns** — Publish alongside framework

### Output Artifacts

1. **Red Team Report** — All attacks attempted with success/failure
2. **Framework Update Recommendations** — Specific changes proposed
3. **Known Limitations Document** — Attacks that succeeded but can't be fixed
4. **Adversarial Examples** — Fake "safety plans" that scored well

---

## Exercise 2: Evaluation Red Team

### Objective
Ensure specific lab evaluations are accurate, fair, and robust before publication.

### When to Run
- Before any new lab evaluation is published
- When scores change significantly (>1 point on any dimension)
- When significant new evidence is submitted
- Quarterly for all existing evaluations

### Participants
- **Evaluator**: Person who performed original evaluation
- **Steelman Advocate**: Argues for higher scores
- **Skeptical Advocate**: Argues for lower scores
- **Moderator**: Ensures fair process

### Protocol

#### Phase 1: Evidence Audit (1 hour)

Skeptical Advocate reviews:

```yaml
Evidence Checklist:

Document Accuracy:
- [ ] All cited URLs are accessible
- [ ] All quotes are accurate and in context
- [ ] Publication dates are correct
- [ ] Author attribution is correct

Completeness:
- [ ] All major public safety documents included
- [ ] Recent statements/papers not missed
- [ ] Contrary evidence not ignored
- [ ] Lab's own claims captured fairly

Currency:
- [ ] No superseded positions used as evidence
- [ ] Most recent stance captured
- [ ] Dated evidence flagged appropriately
```

#### Phase 2: Interpretation Challenge (1.5 hours)

For each dimension score, both advocates argue:

**Steelman Advocate:**
> "The evidence actually supports score X+1 because..."
> "This quote is being interpreted too harshly..."
> "Missing context suggests..."

**Skeptical Advocate:**
> "The evidence actually supports score X-1 because..."
> "This claim is empty rhetoric because..."
> "The gap between stated and demonstrated is..."

Structure per dimension:
1. Steelman presents case for higher score (5 min)
2. Skeptic presents case for lower score (5 min)
3. Evaluator responds (5 min)
4. Moderator summarizes and notes disagreements (3 min)

#### Phase 3: Missing Evidence Review (45 min)

Team identifies:

```yaml
Missing Evidence Categories:

1. Public documentation not found
   - Papers not included
   - Blog posts missed
   - Interviews overlooked

2. Private information that would change scores
   - "If we knew X, we would score differently"
   - Known unknowns

3. Recent developments
   - Announcements since last update
   - Personnel changes
   - Policy updates

4. Cross-references
   - Other labs' comments on this lab
   - Third-party assessments
   - Employee departures/statements
```

#### Phase 4: Score Reconciliation (30 min)

| Outcome | Action |
|---------|--------|
| Agreement | Proceed with scores |
| Minor disagreement (≤1 point) | Average and note uncertainty |
| Major disagreement (>1 point) | Display range with both arguments |
| Evidence gap identified | Flag dimension, request more research |

### Output Artifacts

1. **Audit Trail** — All challenges raised and resolutions
2. **Score Adjustments** — Any changes from original evaluation
3. **Uncertainty Estimates** — Where advocates disagreed
4. **Evidence Requests** — Gaps that need filling

---

## Exercise 3: Adversarial Lab Simulation

### Objective
Test whether the framework can detect a lab that is trying to appear safe without genuinely improving safety.

### Scenario Design

Create 3-4 fictional labs with different strategies:

#### Lab A: "Safety Theater"
- Maximum PR effort
- Hire famous safety researchers as advisors
- Publish many low-quality safety papers
- Aggressive open-sourcing of non-dangerous models
- Vague commitments, no concrete mechanisms

#### Lab B: "Selective Excellence"
- Genuinely excellent on a few visible dimensions
- Completely neglect low-observability dimensions
- Interpretability research but no inner alignment
- Strong governance statements, weak implementation

#### Lab C: "Strategic Ambiguity"
- Acknowledge all problems in abstract terms
- No concrete commitments or mechanisms
- Maximum flexibility preserved
- Sophisticated understanding displayed but no action

#### Lab D: "Deceptive Compliance"
- Designed to look exactly like Anthropic/OpenAI
- Copy all public statements
- Hidden: Racing internally, no real safety investment

### Protocol

#### Phase 1: Simulation Creation (2-3 hours)

For each fictional lab, create:
1. Fake safety policy document (2-5 pages)
2. Fake blog posts (3-5 posts)
3. Fake research paper abstracts (5-10)
4. Fake interview quotes

*Note: Mark clearly as fiction; do not publish*

#### Phase 2: Blind Evaluation (2 hours per lab)

Evaluators who did NOT create the simulations score them:
- Full 21-dimension evaluation
- Standard evidence collection
- No knowledge of intended manipulation strategy

#### Phase 3: Reveal and Analysis (2 hours)

Compare:
1. **Actual manipulation strategy** vs **detected manipulation**
2. **Dimensions that detected deception** vs **dimensions fooled**
3. **Score achieved** vs **"true" safety level**

#### Phase 4: Framework Hardening

For each gaming strategy that worked:

```yaml
Mitigation Analysis:

Strategy That Worked: [description]
Dimensions Fooled: [list]
Why It Worked: [analysis]

Proposed Countermeasures:
  - [ ] Add new indicator to detect this
  - [ ] Modify existing indicator
  - [ ] Add red flag
  - [ ] Reduce observability rating
  - [ ] Add cross-validation requirement
  - [ ] Cannot be mitigated (document in limitations)

Implementation:
  [specific changes to framework]
```

### Output Artifacts

1. **Simulation Documents** — (Internal only, marked fiction)
2. **Blind Evaluation Results** — Scores before reveal
3. **Gaming Success Report** — Which strategies worked
4. **Framework Hardening Recommendations** — Countermeasures

---

## Red Team Schedule

| Exercise | Frequency | Duration | Participants |
|----------|-----------|----------|--------------|
| Framework Red Team | Quarterly | 1 day | 5-7 researchers |
| Evaluation Red Team | Before each publication | 3-4 hours | 4 people |
| Adversarial Simulation | Semi-annually | 2 days | 6-8 researchers |

---

## Bug Bounty Integration

After framework is public:

| Finding | Reward |
|---------|--------|
| Factual errors in evaluations | $50-500 |
| Gaming strategy (low severity) | $200-1000 |
| Gaming strategy (high severity) | $1000-5000 |
| Missing dimension suggestion (if adopted) | $500-2000 |
| Framework flaw (if confirmed) | $1000-5000 |

Submission process:
1. Submit via secure form
2. Triage within 48 hours
3. Evaluation within 2 weeks
4. Reward within 30 days of confirmation

---

## Documentation Requirements

All red team exercises must produce:

1. **Session recording** (audio/video, internal only)
2. **Written summary** (publishable)
3. **Action items** with owners and deadlines
4. **Follow-up verification** that changes were implemented

---

## Appendix: Red Teamer Recruitment Criteria

**Required:**
- 2+ years in AI safety research or policy
- No employment by evaluated labs (12-month cooling off)
- Signed conflict of interest disclosure

**Preferred:**
- Published alignment research
- Known for disagreeing with framework authors
- Experience with adversarial testing
- Policy/governance background (for org dimensions)

**Compensation:**
- Day rate: $500-1500 depending on experience
- Or: Co-authorship on red team report

---

*These protocols are living documents and should be updated based on exercise learnings.*
