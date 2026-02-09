# AI Safety Plans Comparison - Lab Outreach Package

## For Lab Representatives

This package contains templates for engaging AI labs to participate in the safety plans comparison project.

---

## Template 1: Initial Outreach Email

**Subject: Invitation to Participate - AI Safety Plans Comparison Project**

Dear [Lab Safety/Policy Lead],

I'm reaching out regarding the **AI Safety Plans Comparison Project** — an open, transparent initiative to systematically evaluate and compare AI lab safety approaches using a framework based on alignment research.

**Why This Matters:**
- Creates accountability for safety commitments across the industry
- Provides researchers and policymakers with standardized comparison
- Helps identify industry-wide gaps in addressing alignment challenges

**Your Current Evaluation:**
We have completed a preliminary evaluation of [Lab Name] based on publicly available documentation. Your current score is **[X.X]/4.0**, ranking [Nth] among [N] labs evaluated.

**Key Findings for [Lab Name]:**
- **Strengths**: [List 2-3 top-scoring dimensions]
- **Gaps identified**: [List 2-3 lowest-scoring or missing dimensions]

**We Invite You To:**
1. **Review the draft evaluation** (attached) before publication
2. **Submit additional documentation** we may have missed
3. **Correct any factual errors** in our analysis
4. **Optionally participate in an interview** for deeper assessment

**Response Window:** 2 weeks before publication

**Our Commitment:**
- All methodology is publicly documented
- Your response will be incorporated and credited
- Disagreements will be displayed alongside our evaluation
- You may submit evidence confidentially if needed

Please let me know if you'd like to schedule a call to discuss.

Best regards,
[Name]
AI Safety Plans Comparison Project

---

## Template 2: Low-Documentation Labs (xAI, Mistral)

**Subject: Request for Safety Documentation - AI Safety Plans Comparison**

Dear [Lab Name] Team,

The AI Safety Plans Comparison Project is evaluating major AI labs on 21 dimensions of safety and alignment readiness. Our preliminary evaluation of [Lab Name] is currently scoring **[0.5-0.7]/4.0** due to limited public documentation.

**We found:**
- [X] public safety documents available
- Significant gaps in documentation for: interpretability, corrigibility, deceptive alignment, scalable oversight, and other technical alignment dimensions

**This may not reflect your actual practices.** Many labs have internal safety work not reflected in public materials.

**We invite [Lab Name] to:**
1. **Share existing safety documentation** we may have missed
2. **Publish new safety documentation** if none currently exists
3. **Participate in a confidential interview** about your safety approach
4. **Review and respond to our preliminary evaluation**

If [Lab Name] has substantive safety practices not documented publicly, this is an opportunity to demonstrate them and improve your evaluation.

**Note:** Labs that do not respond will be published with scores based solely on publicly available information, with "no response received" noted.

Best regards,
[Name]

---

## Template 3: Thank You / Follow-Up

**Subject: Thank You for Engaging - Next Steps**

Dear [Name],

Thank you for [reviewing our evaluation / submitting additional documentation / participating in an interview].

**Next Steps:**
1. We will incorporate your [corrections/evidence/feedback] into the evaluation
2. Updated draft will be shared by [date]
3. Final evaluation will be published on [date]

**Changes Made Based on Your Input:**
- [Dimension]: Score adjusted from X to Y because [evidence]
- [Factual correction]: Updated [specific item]
- [Added evidence]: Incorporated [document/statement]

Your participation strengthens the integrity of this project and contributes to industry-wide transparency on AI safety.

Best regards,
[Name]

---

## Documentation Request Checklist

When reaching out to labs, request the following categories:

### Tier 1: Essential (affects many dimensions)
- [ ] AI safety research agenda / strategy document
- [ ] Responsible scaling / deployment policy
- [ ] Safety governance structure description
- [ ] Red-teaming / capability evaluation methodology

### Tier 2: Technical (affects technical alignment dimensions)
- [ ] Interpretability research publications / blog posts
- [ ] Alignment research publications
- [ ] RLHF / training safety methodology
- [ ] Deception/manipulation evaluation approach

### Tier 3: Organizational (affects governance dimensions)
- [ ] Leadership safety commitments / statements
- [ ] Safety team structure and leadership
- [ ] External safety collaboration / audits
- [ ] Incident response procedures

---

## Response Tracking

| Lab | Initial Outreach | Response | Follow-up | Final Status |
|-----|------------------|----------|-----------|--------------|
| Anthropic | [Date] | [Status] | [Date] | |
| DeepMind | [Date] | [Status] | [Date] | |
| OpenAI | [Date] | [Status] | [Date] | |
| Meta AI | [Date] | [Status] | [Date] | |
| Mistral AI | [Date] | [Status] | [Date] | |
| xAI | [Date] | [Status] | [Date] | |

---

## Handling Lab Responses

### If Lab Provides New Documentation:
1. Add to `data/labs/{lab}/` with proper manifest entry
2. Re-run evaluation with new documents
3. Update comparison matrix
4. Acknowledge contribution in evaluation notes

### If Lab Disputes Evaluation:
1. Document the dispute with their stated reasoning
2. Review cited evidence
3. If disagreement persists, display both interpretations:
   - "Project evaluation: X/4 because [reason]"
   - "Lab disputes: They argue Y because [reason]"

### If Lab Does Not Respond:
1. Note "Lab did not respond to outreach" in evaluation
2. Publish based on public information only
3. Invitation to respond remains open post-publication
