# Anthropic: Responsible Scaling Policy (RSP)

*Source: https://www.anthropic.com/news/anthropics-responsible-scaling-policy*

---

## Overview

The Responsible Scaling Policy (RSP) is a series of technical and organizational protocols that Anthropic has adopted to help manage the risks of developing increasingly capable AI systems.

As AI models become more capable, Anthropic believes they will create major economic and social value, but will also present increasingly severe risks. The RSP focuses on **catastrophic risks** – those where an AI model directly causes large-scale devastation.

---

## Sources of Catastrophic Risk

1. **Deliberate misuse** - e.g., use by terrorists or state actors to create bioweapons
2. **Autonomous harm** - models acting in ways contrary to the intent of their designers

---

## AI Safety Levels (ASL) Framework

The RSP defines AI Safety Levels (ASL) for addressing catastrophic risks, modeled loosely after the US government's **biosafety level (BSL) standards** for handling dangerous biological materials.

The basic idea is to require safety, security, and operational standards appropriate to a model's potential for catastrophic risk, with higher ASL levels requiring increasingly strict demonstrations of safety.

### ASL-1: No Meaningful Catastrophic Risk
- Example: 2018 LLMs or AI systems that only play chess
- Systems that pose no meaningful catastrophic risk

### ASL-2: Early Signs of Dangerous Capabilities
- Systems that show early signs of dangerous capabilities
- Example: ability to give instructions on how to build bioweapons
- BUT: Information not yet useful due to insufficient reliability or not providing information beyond what search engines couldn't provide
- **Current LLMs, including Claude, appear to be ASL-2**
- Measures overlap significantly with White House commitments

### ASL-3: Substantial Increase in Catastrophic Misuse Risk
- Systems that substantially increase the risk of catastrophic misuse compared to non-AI baselines (e.g. search engines or textbooks)
- OR systems that show low-level autonomous capabilities
- Requires:
  - Stricter standards requiring intense research and engineering effort
  - Unusually strong security requirements
  - Commitment not to deploy ASL-3 models if they show ANY meaningful catastrophic misuse risk under adversarial testing by world-class red-teamers
  - (Not merely a commitment to perform red-teaming, but to not deploy if risks found)

### ASL-4 and Higher (ASL-5+)
- Not yet defined as it is too far from present systems
- Will likely involve qualitative escalations in:
  - Catastrophic misuse potential
  - Autonomy
- May require methods of assurance that are unsolved research problems today
- Example: Using interpretability methods to demonstrate mechanistically that a model is unlikely to engage in certain catastrophic behaviors
- **Commitment: ASL-4 measures will be written before reaching ASL-3**

---

## Key Design Principles

The ASL system is designed to strike a balance between:
- Effectively targeting catastrophic risk
- Incentivizing beneficial applications and safety progress

### Pause Mechanism
- The ASL system implicitly requires Anthropic to **temporarily pause training** of more powerful models if AI scaling outstrips ability to comply with necessary safety procedures
- BUT: Directly incentivizes solving safety issues as a way to unlock further scaling
- Allows using most powerful models from previous ASL level as tools for developing safety features for next level

### Industry-Wide Benefits
If adopted as a standard across frontier labs, Anthropic hopes this might create a **"race to the top"** dynamic where competitive incentives are directly channeled into solving safety problems.

---

## Governance

- RSP has been **formally approved by Anthropic's board**
- Changes must be approved by the board following consultations with the **Long Term Benefit Trust**
- Procedural safeguards ensure the integrity of the evaluation process

---

## Current Impact on Products

- RSP will not alter current uses of Claude or disrupt availability of products
- Analogous to pre-market testing and safety feature design in automotive or aviation industry
- Goal: Rigorously demonstrate safety of a product before release

---

## Iteration Commitment

These commitments are Anthropic's current best guess, and an early iteration that they will build on. The fast pace and many uncertainties of AI imply that, unlike the relatively stable BSL system, **rapid iteration and course correction will almost certainly be necessary**.

---

## Acknowledgments

Anthropic thanks **ARC Evals** for their key insights and expertise, particularly regarding evaluations for autonomous capabilities. ARC Evals' leadership in originating the broader Responsible Scaling Policy framework inspired Anthropic's approach.
