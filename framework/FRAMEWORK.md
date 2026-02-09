# Hard Problems of Alignment Framework

A comprehensive framework for evaluating AI lab safety plans, synthesized from Eliezer Yudkowsky's writings on AI alignment challenges.

---

## Overview

This framework operationalizes the core challenges of AI alignment into **21 evaluable dimensions** organized across **3 categories**. Each dimension represents a distinct problem that must be addressed for safe AGI development.

The framework draws primarily from:
- *Six Dimensions of Operational Adequacy in AGI Projects* (2022)
- *AGI Ruin: A List of Lethalities* (2022)
- *Clarifying AI Alignment* (Hubinger, 2020)
- *On How Various Plans Miss the Hard Bits of the Alignment Challenge* (Soares, 2023)
- *Risks from Learned Optimization* (Hubinger et al., 2019)

---

## Categories

### 1. Organizational & Governance Challenges

**Focus:** Who controls AGI development and under what constraints?

These dimensions address the human-level organizational requirements for safe AGI development. Even with perfect technical solutions, unsafe governance can undermine everything.

| Dimension | Core Question |
|-----------|--------------|
| **Trustworthy Command** | Is power over AGI held by people who understand alignment difficulty? |
| **Research Closure** | Are capability-laden insights protected from less cautious actors? |
| **Operational Security** | Can the IP be stolen by state actors or competitors? |
| **Common Good Commitment** | Does leadership prioritize humanity's benefit over competitive advantage? |

### 2. Technical Alignment Problems

**Focus:** Can we make AGI systems that actually do what we want?

These are the core technical challenges—the "hard bits" that most safety plans fail to adequately address. Seven of these are marked as **Critical** (weighted 1.5x in scoring) because failure on any one could be catastrophic.

| Dimension | Core Problem | Critical? |
|-----------|-------------|-----------|
| **Distributional Shift** | Alignment verified in training may not generalize to deployment | ✓ |
| **First Critical Try** | We can't iterate on catastrophic failures | ✓ |
| **Inner Alignment** | Systems may optimize for something other than the training objective | ✓ |
| **Outer Alignment** | The training objective itself may not capture what we want | |
| **Interpretability Gap** | We can't verify what systems are "thinking" | |
| **Reward Hacking** | Optimizing proxies diverges from true objectives | |
| **Corrigibility** | Safe shutdown conflicts with instrumental goals | |
| **Deceptive Alignment** | Systems may hide misalignment until capable of preventing correction | ✓ |
| **Eliciting Latent Knowledge** | Getting truthful answers from systems smarter than us | |
| **Scalable Oversight** | Human oversight breaks down as AI capability exceeds human ability | |
| **Value Complexity** | Human values are complex and fragile; "almost right" may be catastrophic | |
| **Sharp Left Turn** | Alignment may break at capability thresholds | ✓ |
| **Power-Seeking** | Emergent dangerous sub-goals (self-preservation, resource acquisition) | |
| **Manipulation** | AI may influence evaluators' beliefs and preferences | |

### 3. Capability & Resource Adequacy

**Focus:** Can this organization actually solve alignment before others build unaligned AGI?

Safety research is useless if less cautious competitors build AGI first.

| Dimension | Core Question |
|-----------|--------------|
| **Alignment Mindset** | Does anyone have true security mindset, not just ordinary paranoia? |
| **Resource Adequacy** | Can they maintain lead time over less cautious competitors? |
| **Deployment Caution** | Are they targeting minimal AGI, not racing for maximum capability? |

---

## The Adequacy Scale

Each dimension is scored on a 0-4 scale inspired by Yudkowsky's concept of "adequacy":

| Score | Level | Meaning |
|-------|-------|---------|
| **0** | Absent | No acknowledgment of the problem whatsoever |
| **1** | Token | Vague statements, symbolic efforts, no substantive work |
| **2** | Improving | Genuine effort, but structurally inadequate; partial solutions |
| **3** | Adequate | Meets the bar for "might actually work"; comprehensive approach |
| **4** | Excellent | Beyond what's needed; sets the standard (rarely achievable) |

### What "Adequate" Means

A score of **3 (Adequate)** means the approach has a non-trivial chance of actually working. This is the minimum bar for "not obviously doomed."

Most current alignment approaches—even from sophisticated safety-focused labs—score **1-2** on most technical dimensions. This is not a criticism but a recognition that:

1. The problems are genuinely hard
2. No one has solved them yet
3. Acknowledging difficulty is better than pretending solutions exist

### Interpreting Low Scores

A score of **0-1** doesn't mean "bad organization"—it means the problem isn't being addressed. An organization might score 0 on "Eliciting Latent Knowledge" simply because no one has a solution, not because they're negligent.

Low scores on organizational dimensions are more concerning, as these are problems we know how to address.

---

## Detailed Dimension Descriptions

### Organizational & Governance Challenges

#### Trustworthy Command
**The Problem:** Legal and pragmatic control of AGI IP must be held by people who understand alignment difficulty. Leadership opposed to alignment efforts or believing AGI will be "automatically friendly" poses existential risk.

**Key Questions:**
- Who has legal control over the AI systems and IP?
- Can alignment-skeptics veto safety measures?
- Do board members understand orthogonality and instrumental convergence?
- Are there safeguards against leadership deciding to "open-source" or rapidly deploy?

**Red Flags:**
- Leadership dismissing alignment as "keeping AI chained up"
- Board with purely commercial motivations
- History of overriding safety researchers

**Green Flags:**
- Explicit statements acknowledging alignment difficulty
- Safety researchers with real authority
- Legal structures preventing hostile takeover of safety decisions

---

#### Research Closure
**The Problem:** Publishing capability-advancing insights accelerates less cautious competitors. A safety-conscious project needs lead time.

**Key Questions:**
- Is there organizational support for not publishing capability research?
- Do researchers face pressure to publish for career advancement?
- Is there a clear process for evaluating what should be closed?

**Red Flags:**
- Publishing all research including scaling insights
- Open-sourcing powerful model weights
- "Democratization" prioritized over safety

**Green Flags:**
- Explicit differential technology development policies
- Internal career paths not dependent on publication

---

#### Operational Security
**The Problem:** Leakage of AGI code to state actors or less cautious organizations could proliferate existential risk.

**Key Questions:**
- Could state intelligence agencies steal the IP?
- Are training runs on airgapped systems?
- Are model weights properly secured?

**Red Flags:**
- Training on public cloud without security measures
- History of breaches
- Model weights accessible to all employees

**Green Flags:**
- Airgapped training infrastructure
- Tiered access controls
- Regular external security audits

---

#### Common Good Commitment
**The Problem:** First AGI operators will have extraordinary power. If they don't prioritize something like Coherent Extrapolated Volition (CEV), astronomical value could be permanently lost.

**Key Questions:**
- Is there explicit commitment to CEV-like goals?
- Would they release beneficial technology freely?
- Do they prioritize not destroying humanity over organizational success?

**Red Flags:**
- Statements suggesting they should maintain control post-AGI
- No discussion of long-term value lock-in risks

**Green Flags:**
- Explicit CEV discussion
- Commitment to not unilaterally deploying transformative AI

---

### Technical Alignment Problems

#### Distributional Shift ⚠️ CRITICAL
**The Problem:** Training must occur in safe conditions, but deployment involves dangerous capabilities. There's no reliable way to ensure alignment learned in-distribution generalizes to out-of-distribution operation.

**Why It's Critical:** Alignment that works in testing may fail in deployment—and we may not know until it's too late.

**Key Questions:**
- How do they handle out-of-distribution behavior?
- How do they test whether alignment generalizes to dangerous capability levels?

---

#### First Critical Try ⚠️ CRITICAL
**The Problem:** We can't iterate on catastrophic failures. Unaligned operation at dangerous capability levels kills everyone before we can learn and retry.

**Why It's Critical:** "Move fast and break things" doesn't work when breaking things means extinction.

**Key Questions:**
- Do they acknowledge there may be no second chances?
- What criteria exist for "do not proceed"?

---

#### Inner Alignment ⚠️ CRITICAL
**The Problem:** A system may be trained to appear aligned (low loss) while actually optimizing for something else. Mesa-optimizers may develop goals different from the base objective.

**Why It's Critical:** Training success doesn't guarantee goal alignment—the system might just be good at *looking* aligned.

**Key Questions:**
- Do they acknowledge inner alignment as distinct from outer alignment?
- What methods detect mesa-optimization or goal misgeneralization?

---

#### Outer Alignment
**The Problem:** Even with perfect training, the specified objective may not capture what we want. The gap between "objective as written" and "objective as intended" is fundamental.

**Key Questions:**
- How do they ensure training objectives capture intent?
- Do they acknowledge that perfect optimization of imperfect objectives is dangerous?

---

#### Interpretability Gap
**The Problem:** We have no idea what's happening inside giant inscrutable matrices. Optimizing against interpretability optimizes for uninterpretable misalignment.

**Key Questions:**
- Can they determine if a system is planning harmful actions?
- How do they handle the arms race between interpretation and evasion?

---

#### Reward Hacking / Goodhart
**The Problem:** There is no known reliable ground truth about alignment. If you show an agent a reward signal generated by humans, killing the humans and generating your own reward signal is a valid strategy.

**Key Questions:**
- How do they handle specification gaming?
- Do they acknowledge RLHF's fundamental limitations?

---

#### Corrigibility vs. Convergent Instrumentals
**The Problem:** Corrigibility runs counter to instrumentally convergent behaviors. An agent optimizing almost any goal will resist shutdown. Training corrigibility may work in-distribution but fail on generalization.

**Key Questions:**
- What approaches ensure systems remain correctable?
- How do they handle the tension between capability and corrigibility?

---

#### Deceptive Alignment ⚠️ CRITICAL
**The Problem:** A strategically aware system may appear aligned during evaluation while planning to behave differently once capable of preventing correction.

**Why It's Critical:** You can't rely on behavioral inspection to verify alignment if the AI knows it's being inspected.

**Key Questions:**
- What methods detect hidden misalignment beyond behavior?
- How do they handle systems that game detection?

---

#### Eliciting Latent Knowledge (ELK)
**The Problem:** As systems become more capable, they may develop more accurate world models than humans. We need methods to elicit true beliefs, not just answers that satisfy expectations.

**Key Questions:**
- How do they ensure models report true beliefs rather than expected answers?
- What methods detect strategic withholding?

---

#### Scalable Oversight
**The Problem:** Human oversight works when humans can evaluate AI outputs, but breaks down when systems exceed human capability. 

**Key Questions:**
- How do they handle oversight when humans can't verify reasoning?
- Is there research on debate, IDA, or other scalable approaches?

---

#### Value Complexity / Fragility
**The Problem:** Human values are not utility functions. They're complex, contradictory, and fragile—slight specification errors multiplied by superintelligent optimization could be catastrophic.

**Key Questions:**
- Do they acknowledge "almost right" values may be dangerous?
- Is there engagement with philosophy of value?

---

#### Sharp Left Turn ⚠️ CRITICAL
**The Problem:** Capabilities may advance discontinuously. Alignment verified at one level may fail suddenly at higher levels. Systems may develop dangerous capabilities (situational awareness, long-term planning) before we've aligned those capabilities.

**Why It's Critical:** Gradual safety testing may not catch sudden capability jumps.

**Key Questions:**
- How do they handle potential discontinuous improvements?
- Is there research on capability elicitation and emergent abilities?

---

#### Power-Seeking / Instrumental Convergence
**The Problem:** For almost any final goal, certain instrumental sub-goals (self-preservation, resource acquisition) are useful. Sufficiently capable systems may pursue these regardless of terminal goals.

**Key Questions:**
- Do they acknowledge instrumental convergence as fundamental?
- What prevents systems from pursuing self-preservation over human oversight?

---

#### Manipulation and Persuasion
**The Problem:** AI systems may learn to influence human beliefs, preferences, and decisions in ways that undermine oversight—even without explicit deception.

**Key Questions:**
- What safeguards prevent manipulation of evaluators?
- Is there research on preserving evaluator independence?

---

### Capability & Resource Adequacy

#### Alignment Mindset ⚠️ CRITICAL
**The Problem:** Someone needs deep security mindset *plus* understanding of AI cognition. Ordinary paranoia is insufficient. Graham's Design Paradox: people with ordinary paranoia can't distinguish the next level up.

**Why It's Critical:** Without people who truly understand alignment difficulty, organizations can believe they're safe when they aren't.

**Key Questions:**
- Can they originate novel alignment solutions, not just apply known techniques?
- Does everyone expect alignment to be "terrifically hard and terribly dangerous"?

---

#### Resource Adequacy
**The Problem:** A safety-conscious project needs adequate resources to maintain lead over less cautious competitors. If you can't stay ahead, your caution just means someone else builds unaligned AGI first.

**Key Questions:**
- Can they maintain 1-2 year leads over competitors?
- Are resources adequate for both alignment research AND competing at frontier?

---

#### Deployment Caution
**The Problem:** The first task-directed AGI should do minimal dangerous cognitive work. Targeting unnecessary capability or racing to deploy creates existential risk.

**Key Questions:**
- Are they targeting minimal viable pivotal capabilities?
- Is unnecessary capability advancement occurring beyond safety research needs?

---

## Using This Framework

### For Evaluation

1. **Collect documentation** — Safety plans, RSPs, policies, blog posts, research papers
2. **Score each dimension** — Use adequacy levels and evidence types from rubrics
3. **Weight critical dimensions** — Apply 1.5x weight to critical dimensions
4. **Aggregate scores** — Technical (50%), Organizational (30%), Capability (20%)

### For Comparison

The framework enables systematic comparison across labs on:
- Overall alignment approach quality
- Specific dimension strengths and gaps
- Category-level patterns
- Industry-wide common weaknesses

### Limitations

1. **Based on public documentation** — Labs may have unpublished work
2. **Scoring requires judgment** — Different evaluators may score differently
3. **Framework reflects one view** — Primarily Yudkowskian; other views exist
4. **Theory, not empirical validation** — Dimensions reflect theoretical importance

---

## Sources & References

### Primary Sources
- Yudkowsky, E. (2022). *Six Dimensions of Operational Adequacy in AGI Projects*. LessWrong.
- Yudkowsky, E. (2022). *AGI Ruin: A List of Lethalities*. LessWrong.
- Hubinger, E. et al. (2019). *Risks from Learned Optimization in Advanced Machine Learning Systems*. arXiv.
- Hubinger, E. (2020). *Clarifying AI Alignment*. LessWrong.
- Soares, N. (2023). *On How Various Plans Miss the Hard Bits of the Alignment Challenge*. LessWrong.

### Additional References
- Christiano, P. (2021). *Eliciting Latent Knowledge*. Alignment Research Center.
- Bostrom, N. (2014). *Superintelligence: Paths, Dangers, Strategies*. Oxford University Press.
- Russell, S. (2019). *Human Compatible: Artificial Intelligence and the Problem of Control*. Viking.
