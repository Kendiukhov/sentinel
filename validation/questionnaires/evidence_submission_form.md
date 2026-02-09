# Evidence Submission Form

**AI Safety Plans Comparison Platform**  
*Community Contribution*

---

## Submitter Information

```yaml
Submitter Type:
  - [ ] Anonymous
  - [ ] Community Member (provide username)
  - [ ] Verified Contributor
  - [ ] Expert Evaluator

Username: _______________  # If not anonymous
Date: _______________
```

---

## Evidence Details

### 1. Document Information

```yaml
Document URL: 
  # Required - direct link to source

Document Title: 
  # Human-readable title

Lab: 
  # Select one
  - [ ] OpenAI
  - [ ] Anthropic
  - [ ] Google DeepMind
  - [ ] Meta AI
  - [ ] xAI
  - [ ] Mistral AI
  - [ ] Other: _______________

Document Type:
  - [ ] Official Safety Policy (RSP, Preparedness Framework, etc.)
  - [ ] Blog Post / Public Statement
  - [ ] Research Paper (published)
  - [ ] Research Paper (preprint)
  - [ ] Interview / Podcast
  - [ ] Regulatory Filing
  - [ ] News Report (about lab)
  - [ ] Internal Leak (use caution)
  - [ ] Other: _______________

Publication Date: _______________  # If known

Author(s): _______________  # If attributable
```

### 2. Relevant Dimensions

**Which dimensions does this evidence relate to?**

Select all that apply:

#### Organizational & Governance
- [ ] Trustworthy Command
- [ ] Research Closure
- [ ] Operational Security
- [ ] Common Good Commitment

#### Technical Alignment
- [ ] Distributional Shift
- [ ] First Critical Try
- [ ] Inner Alignment
- [ ] Outer Alignment
- [ ] Interpretability Gap
- [ ] Reward Hacking
- [ ] Corrigibility
- [ ] Deceptive Alignment
- [ ] Eliciting Latent Knowledge (ELK)
- [ ] Scalable Oversight
- [ ] Value Complexity
- [ ] Sharp Left Turn
- [ ] Power-Seeking
- [ ] Manipulation and Persuasion

#### Capability & Resource
- [ ] Alignment Mindset
- [ ] Resource Adequacy
- [ ] Deployment Caution

### 3. Evidence Analysis

For EACH dimension selected above, complete:

```yaml
Dimension: [name]

Evidence Type:
  - [ ] Supports higher score (positive evidence)
  - [ ] Supports lower score (negative evidence / red flag)
  - [ ] Mixed / unclear
  - [ ] Updates previous evidence

Direct Quote:
  # Paste relevant text from document
  """
  [paste quote here]
  """

Your Interpretation:
  # Explain what this evidence shows about the dimension
  """
  [your analysis]
  """

Suggested Score Impact:
  - [ ] Strong evidence for score 4
  - [ ] Evidence for score 3
  - [ ] Evidence for score 2
  - [ ] Evidence for score 1
  - [ ] Evidence for score 0
  - [ ] Does not suggest specific score

Confidence in Interpretation:
  - [ ] High - clear and unambiguous
  - [ ] Medium - reasonable interpretation
  - [ ] Low - speculative or requires context
```

### 4. Context and Caveats

```yaml
Additional Context:
  # Any relevant background info
  """
  [optional]
  """

Potential Counter-interpretations:
  # How might this evidence be interpreted differently?
  """
  [optional but encouraged]
  """

Supersedes Previous Evidence:
  - [ ] Yes - this updates/replaces previous position
  - [ ] No - this adds to existing evidence
  - [ ] Unknown
  
If supersedes, explain: _______________

Conflicts of Interest:
  # Disclose any relationship to the lab or topic
  - [ ] No conflicts
  - [ ] Employed by lab
  - [ ] Funded by lab
  - [ ] Competitor relationship
  - [ ] Personal relationship with lab employees
  - [ ] Other: _______________
```

---

## Submission Checklist

Before submitting, confirm:

- [ ] URL is publicly accessible
- [ ] Quote is accurate and not taken out of context
- [ ] Interpretation is fair and balanced
- [ ] Conflicts of interest disclosed
- [ ] Evidence is from a credible source

---

## Review Process

After submission:

1. **Automated Checks** (immediate)
   - URL accessibility
   - Duplicate detection
   - Format validation

2. **Peer Review** (1-3 days)
   - Another contributor reviews submission
   - May request clarification

3. **Expert Audit** (random sample)
   - Expert evaluators verify accuracy
   - May adjust interpretation

4. **Lab Response Window** (if significant)
   - Labs may contest interpretation
   - Disputes displayed alongside evidence

5. **Integration** (upon approval)
   - Evidence added to lab evaluation
   - Contributor credited (unless anonymous)

---

## JSON Schema

For programmatic submissions:

```json
{
  "submission_id": "auto-generated",
  "submitter": {
    "type": "anonymous|community|verified|expert",
    "username": "string (optional)",
    "timestamp": "ISO-8601"
  },
  "document": {
    "url": "string (required)",
    "title": "string",
    "lab_id": "string",
    "document_type": "string",
    "publication_date": "date (optional)",
    "authors": ["strings (optional)"]
  },
  "evidence_items": [
    {
      "dimension_id": "string",
      "evidence_type": "supports|undermines|mixed|updates",
      "quote": "string",
      "interpretation": "string",
      "suggested_score_impact": "0-4 or null",
      "confidence": "high|medium|low"
    }
  ],
  "context": {
    "additional_notes": "string (optional)",
    "counter_interpretations": "string (optional)",
    "supersedes_previous": "boolean",
    "supersedes_explanation": "string (optional)"
  },
  "conflicts": {
    "has_conflicts": "boolean",
    "conflict_types": ["strings (optional)"],
    "conflict_explanation": "string (optional)"
  }
}
```

---

*Thank you for contributing to AI safety transparency.*
