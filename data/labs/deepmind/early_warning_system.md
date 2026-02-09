# DeepMind: Early Warning System for Novel AI Risks

*Source: https://deepmind.google/discover/blog/an-early-warning-system-for-novel-ai-risks/*
*Author: Toby Shevlane*
*Co-authored with: University of Cambridge, Oxford, Toronto, Montréal, OpenAI, Anthropic, ARC, Centre for Long-Term Resilience, Centre for the Governance of AI*

---

## Overview

To pioneer responsibly at the cutting edge of AI research, we must identify new capabilities and novel risks in AI systems as early as possible.

This framework proposes evaluating general-purpose models against novel threats, including the possibility of **extreme risks** from AI models with strong skills in:
- Manipulation
- Deception  
- Cyber-offense
- Other dangerous capabilities

---

## Why Model Evaluation is Critical

General-purpose models typically learn their capabilities and behaviours during training. However, existing methods for steering the learning process are imperfect.

Previous DeepMind research has explored how **AI systems can learn to pursue undesired goals even when we correctly reward them for good behaviour**.

### Potential Future Dangerous Capabilities

Responsible AI developers must look ahead and anticipate possible future developments. Future general-purpose models may learn dangerous capabilities by default:

- Conduct offensive cyber operations
- Skilfully deceive humans in dialogue
- Manipulate humans into carrying out harmful actions
- Design or acquire weapons (biological, chemical)
- Fine-tune and operate other high-risk AI systems on cloud computing platforms
- Assist humans with any of these tasks

---

## Dual Sources of Risk

1. **Misuse**: People with malicious intentions accessing and misusing model capabilities
2. **Alignment failures**: AI models taking harmful actions even without anybody intending this

---

## Evaluation Framework

Under this framework, AI developers would use model evaluation to uncover:

### 1. Dangerous Capabilities Assessment
To what extent a model has certain 'dangerous capabilities' that could be used to:
- Threaten security
- Exert influence
- Evade oversight

### 2. Alignment Assessment
To what extent the model is prone to applying its capabilities to cause harm (i.e., the model's alignment):
- Confirm model behaves as intended across a very wide range of scenarios
- Where possible, **examine the model's internal workings**

---

## Ingredients for Extreme Risk

The most high-risk cases involve multiple dangerous capabilities combined together. The AI system doesn't need to provide all ingredients, as some capabilities can be outsourced to:
- Humans (users or crowdworkers)
- Other AI systems

### Key Rule of Thumb

> The AI community should treat an AI system as **highly dangerous** if it has a capability profile sufficient to cause extreme harm, assuming it's misused or poorly aligned. To deploy such a system in the real world, an AI developer would need to demonstrate an **unusually high standard of safety**.

---

## Model Evaluation as Governance Infrastructure

Better tools for identifying risky models enable:

1. **Responsible training**: Responsible decisions about whether and how to train models showing early signs of risk
2. **Responsible deployment**: Responsible decisions about whether, when, and how to deploy potentially risky models
3. **Transparency**: Useful and actionable information reported to stakeholders
4. **Appropriate security**: Strong information security controls for models that might pose extreme risks

---

## Evaluation Process Blueprint

The developer conducts evaluations throughout and grants **structured model access** to:
- External safety researchers
- Model auditors

Evaluation results inform risk assessments before model training and deployment.

---

## Limitations and Broader Context

Model evaluation is **not a panacea**. Some risks could slip through the net, for example because they depend too heavily on factors external to the model, such as complex social, political, and economic forces in society.

Model evaluation must be combined with:
- Other risk assessment tools
- Wider dedication to safety across industry, government, and civil society

---

## Related DeepMind Research

- [How can we build human values into AI?](https://deepmind.google/blog/how-can-we-build-human-values-into-ai/)
- [Specification gaming: the flip side of AI ingenuity](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/)
- [How undesired goals can arise with correct rewards](https://deepmind.google/blog/how-undesired-goals-can-arise-with-correct-rewards/)
- [Discovering when an agent is present in a system](https://deepmind.google/blog/discovering-when-an-agent-is-present-in-a-system/)

---

## Conclusion

Having processes for tracking the emergence of risky properties in models, and for adequately responding to concerning results, is a **critical part of being a responsible developer** operating at the frontier of AI capabilities.
