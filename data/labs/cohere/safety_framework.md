# Cohere Safety and Responsibility Framework

*Source: cohere.com/responsibility, February 2025*

## Overview

Cohere is an enterprise AI company focused on building language models for business applications. Their safety approach emphasizes responsible deployment, bias mitigation, and security-first principles.

## Secure AI Frontier Model Framework

Cohere's framework includes five components:
1. **Risk Identification** - Systematic identification of potential risks
2. **Risk Assessment and Mitigation** - Evaluation and mitigation strategies
3. **Risk Assurance Mechanisms** - Verification and validation
4. **Transparency** - Clear communication of capabilities and limitations
5. **Research and External Stakeholder Engagement** - Collaboration with the broader community

## Safety Benchmarks

Models are evaluated on the BOLD (Biases in Open-ended Language Generation) dataset containing nearly 24,000 prompts testing for biases based on:
- Profession
- Gender
- Race
- Religion
- Political ideology

Results show both Command R and Command R+ demonstrate a lack of bias with generations that are very rarely toxic.

## Model Toxicity and Bias Approach

Language models learn statistical relationships from training data which may include toxic language and historical biases. Cohere recommends developers be especially attuned to:

### Toxic Degeneration
Models have safeguards in place to avoid generating harmful text. While effective, it is still possible to encounter toxicity, especially over long conversations.

### Reinforcing Historical Social Biases
Language models capture problematic associations and stereotypes from the internet. They should not be used to make decisions about individuals or groups they belong to.

## Prohibited Use Cases

Cohere prohibits use for:
- Social scoring
- Inciting violence or harm
- Misinformation or political manipulation
- Decisions impacting individuals regarding financial services, employment, or housing
- Child exploitation
- Harassment

## Usage Policy (November 2024)

Key requirements:
- Disclose when users are interacting with AI
- Adhere to child safety regulations
- No generation of hate speech or violent content
- No compromise of security systems

## EU AI Act Commitment

Cohere announced intention to sign the EU AI Act Code of Practice for general-purpose AI models (July 2025), demonstrating commitment to secure and responsible AI development within Europe.

## Safety Training Protocols

Structured safety protocols for AI training include:
- Limiting annotator work hours
- Providing resources for handling toxic content
- Using external vendors for CSAM detection
- Ethical guidelines for data collection
- Bias detection and mitigation frameworks

## Key Characteristics

| Aspect | Status |
|--------|--------|
| Publicly documented safety framework | Yes |
| Bias testing and benchmarks | Yes (BOLD dataset) |
| External audit/assessment | Partial |
| Regulatory engagement | Strong (EU AI Act) |
| Alignment research focus | Moderate |
| Deceptive alignment considerations | Not explicitly addressed |
