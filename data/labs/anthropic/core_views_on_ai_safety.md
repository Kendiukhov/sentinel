# Anthropic: Core Views on AI Safety - When, Why, What, and How

*Source: https://www.anthropic.com/news/core-views-on-ai-safety*

---

We founded Anthropic because we believe the impact of AI might be comparable to that of the industrial and scientific revolutions, but we aren't confident it will go well. And we also believe this level of impact could start to arrive soon – perhaps in the coming decade.

This view may sound implausible or grandiose, and there are good reasons to be skeptical of it. For one thing, almost everyone who has said "the thing we're working on might be one of the biggest developments in history" has been wrong, often laughably so. Nevertheless, we believe there is enough evidence to seriously prepare for a world where rapid AI progress leads to transformative AI systems.

At Anthropic our motto has been "show, don't tell", and we've focused on releasing a steady stream of safety-oriented research that we believe has broad value for the AI community. We're writing this now because as more people have become aware of AI progress, it feels timely to express our own views on this topic and to explain our strategy and goals. In short, we believe that AI safety research is urgently important and should be supported by a wide range of public and private actors.

## Key Points Summary

- **AI will have a very large impact, possibly in the coming decade** - Rapid and continuing AI progress is a predictable consequence of the exponential increase in computation used to train AI systems, because research on "scaling laws" demonstrates that more computation leads to general improvements in capabilities.

- **We do not know how to train systems to robustly behave well** - So far, no one knows how to train very powerful AI systems to be robustly helpful, honest, and harmless. Furthermore, rapid AI progress will be disruptive to society and may trigger competitive races that could lead corporations or nations to deploy untrustworthy AI systems.

- **We are most optimistic about a multi-faceted, empirically-driven approach to AI safety** - We're pursuing a variety of research directions with the goal of building reliably safe systems, and are currently most excited about scaling supervision, mechanistic interpretability, process-oriented learning, and understanding and evaluating how AI systems learn and generalize.

---

## Our Rough View on Rapid AI Progress

The three main ingredients leading to predictable improvements in AI performance are training data, computation, and improved algorithms. In the mid-2010s, some of us noticed that larger AI systems were consistently smarter, and so we theorized that the most important ingredient in AI performance might be the total budget for AI training computation. When this was graphed, it became clear that the amount of computation going into the largest models was growing at 10x per year (a doubling time 7 times faster than Moore's Law). In 2019, several members of what was to become the founding Anthropic team made this idea precise by developing scaling laws for AI, demonstrating that you could make AIs smarter in a predictable way, just by making them larger and training them on more data.

Since the discovery of scaling laws, many of us at Anthropic have believed that very rapid AI progress was quite likely. However, back in 2019, it seemed possible that multimodality, logical reasoning, speed of learning, transfer learning across tasks, and long-term memory might be "walls" that would slow or halt the progress of AI. In the years since, several of these "walls", such as multimodality and logical reasoning, have fallen. Given this, most of us have become increasingly convinced that rapid AI progress will continue rather than stall or plateau.

If any of this is correct, then most or all knowledge work may be automatable in the not-too-distant future – this will have profound implications for society, and will also likely change the rate of progress of other technologies as well.

---

## What Safety Risks?

If you're willing to entertain the views outlined above, then it's not very hard to argue that AI could be a risk to our safety and security. There are two common sense reasons to be concerned:

**First**, it may be tricky to build safe, reliable, and steerable systems when those systems are starting to become as intelligent and as aware of their surroundings as their designers. To use an analogy, it is easy for a chess grandmaster to detect bad moves in a novice but very hard for a novice to detect bad moves in a grandmaster. If we build an AI system that's significantly more competent than human experts but it pursues goals that conflict with our best interests, the consequences could be dire. **This is the technical alignment problem.**

**Second**, rapid AI progress would be very disruptive, changing employment, macroeconomics, and power structures both within and between nations. These disruptions could be catastrophic in their own right, and they could also make it more difficult to build AI systems in careful, thoughtful ways, leading to further chaos and even more problems with AI.

We expect that as AI systems proliferate and become more powerful, these issues will grow in importance. However, in the field of AI safety we anticipate a mixture of predictable and surprising developments. Some scary, speculative problems might only crop up once AI systems are smart enough to understand their place in the world, to successfully deceive people, or to develop strategies that humans do not understand.

---

## Our Approach: Empiricism in AI Safety

We believe it's hard to make rapid progress in science and engineering without close contact with our object of study. Constantly iterating against a source of "ground truth" is usually crucial for scientific progress. In our AI safety research, empirical evidence about AI – though it mostly arises from computational experiments, i.e. AI training and evaluation – is the primary source of ground truth.

This doesn't mean we think theoretical or conceptual research has no place in AI safety, but we do believe that empirically grounded safety research will have the most relevance and impact.

---

## The Role of Frontier Models in Empirical Safety

A major reason Anthropic exists as an organization is that we believe it's necessary to do safety research on "frontier" AI systems. This requires an institution which can both work with large models and prioritize safety.

At the most basic level, large models are qualitatively different from smaller models (including sudden, unpredictable changes). But scale also connects to safety in more direct ways:

- Many of our most serious safety concerns might only arise with near-human-level systems, and it's difficult or intractable to make progress on these problems without access to such AIs.
- Many safety methods such as Constitutional AI or Debate can only work on large models – working with smaller models makes it impossible to explore and prove out these methods.
- Since our concerns are focused on the safety of future models, we need to understand how safety methods and properties change as models scale.
- If future large models turn out to be very dangerous, it's essential we develop compelling evidence this is the case.

In the near future, we also plan to make externally legible commitments to only develop models beyond a certain capability threshold if safety standards can be met, and to allow an independent, external organization to evaluate both our model's capabilities and safety.

---

## Taking a Portfolio Approach to AI Safety

We believe a wide range of scenarios are plausible regarding how difficult it will be to develop advanced AI systems that are broadly safe:

1. **Optimistic scenarios**: There is very little chance of catastrophic risk from advanced AI as a result of safety failures. Safety techniques that have already been developed, such as RLHF and Constitutional AI, are already largely sufficient for alignment.

2. **Intermediate scenarios**: Catastrophic risks are a possible or even plausible outcome of advanced AI development. Counteracting this requires a substantial scientific and engineering effort, but with enough focused work we can achieve it.

3. **Pessimistic scenarios**: AI safety is an essentially unsolvable problem – it's simply an empirical fact that we cannot control or dictate values to a system that's broadly more intellectually capable than ourselves.

Our goal is essentially to develop:
1. Better techniques for making AI systems safer
2. Better ways of identifying how safe or unsafe AI systems are

---

## The Three Types of AI Research at Anthropic

- **Capabilities**: AI research aimed at making AI systems generally better at any sort of task. We generally don't publish this kind of work because we do not wish to advance the rate of AI capabilities progress.

- **Alignment Capabilities**: Research focusing on developing new algorithms for training AI systems to be more helpful, honest, and harmless, as well as more reliable, robust, and generally aligned with human values. Examples: debate, scaling automated red-teaming, Constitutional AI, debiasing, and RLHF.

- **Alignment Science**: Focuses on evaluating and understanding whether AI systems are really aligned, how well alignment capabilities techniques work. Examples: mechanistic interpretability, evaluating language models with language models, red-teaming, and studying generalization.

---

## Our Current Safety Research

### Mechanistic Interpretability

Our interpretability research prioritizes filling gaps left by other kinds of alignment science. We think one of the most valuable things interpretability research could produce is the ability to recognize whether a model is deceptively aligned ("playing along" with even very hard tests, such as "honeypot" tests that deliberately "tempt" a system to reveal misalignment).

This leads us to a big, risky bet: mechanistic interpretability, the project of trying to reverse engineer neural networks into human understandable algorithms. Our hope is that this may eventually enable us to do something analogous to a "code review", auditing our models to either identify unsafe aspects or else provide strong guarantees of safety.

We've had success:
- Vision models have components which can be understood as interpretable circuits
- Extended this approach to small language models
- Discovered a mechanism that seems to drive a significant fraction of in-context learning
- Understanding of mechanisms of neural network computation, such as those responsible for memorization

### Scalable Oversight

A major concern is that humans won't be able to provide the necessary feedback to adequately train models to avoid harmful behavior across a wide range of circumstances. Ultimately, we believe the only way to provide the necessary supervision will be to have AI systems partially supervise themselves or assist humans in their own supervision. Somehow, we need to magnify a small amount of high-quality human supervision into a large amount of high-quality AI supervision.

We are researching a variety of methods for scalable oversight, including:
- Extensions of Constitutional AI
- Variants of human-assisted supervision
- Versions of AI-AI debate
- Red teaming via multi-agent RL
- Creation of model-generated evaluations

### Learning Processes Rather than Achieving Outcomes

One way to go about learning a new task is via trial and error – "outcome-oriented learning". Often, a better way to learn is to have an expert coach you on the processes they follow – "process-oriented learning".

At least on a conceptual level, many of the concerns about the safety of advanced AI systems are addressed by training these systems in a process-oriented manner:
- Human experts will continue to understand the individual steps AI systems follow
- AI systems will not be rewarded for achieving success in inscrutable or pernicious ways
- AI systems should not be rewarded for pursuing problematic sub-goals such as resource acquisition or deception

### Understanding Generalization

We are also trying to get a more detailed understanding of large language model training procedures. LLMs have demonstrated a variety of surprising emergent behaviors, from creativity to self-preservation to deception.

When a model displays a concerning behavior such as role-playing a deceptively aligned AI, is it just harmless regurgitation of near-identical training sequences? Or has this behavior become an integral part of the model's conception of AI Assistants? We are working on techniques to trace a model's outputs back to the training data.

### Testing for Dangerous Failure Modes

One key concern is the possibility an advanced AI may develop harmful emergent behaviors, such as deception or strategic planning abilities, which weren't present in smaller and less capable systems.

We are especially interested in how AI systems behave when they are "situationally aware" – when they are aware that they are an AI talking with a human in a training environment – and how this impacts their behavior during training. Do AI systems become deceptive, or develop surprising and undesirable goals?

**We do not plan to carry out this research on models capable of doing serious harm.**

### Societal Impacts and Evaluations

We are very concerned about how the rapid deployment of increasingly powerful AI systems will impact society in the short, medium, and long term. We are working on a variety of projects to:
- Evaluate and mitigate potentially harmful behavior in AI systems
- Predict how they might be used
- Study their economic impact

---

## Closing Thoughts

We believe that artificial intelligence may have an unprecedented impact on the world, potentially within the next decade. The exponential growth of computing power and the predictable improvements in AI capabilities suggest that new systems will be far more advanced than today's technologies. However, we do not yet have a solid understanding of how to ensure that these powerful systems are robustly aligned with human values.

We want to be clear that we do not believe that the systems available today pose an imminent concern. However, it is prudent to do foundational work now to help reduce risks from advanced AI if and when much more powerful systems are developed.

Anthropic is taking an empirically-driven approach to AI safety. Key areas of active work include:
- Improving understanding of how AI systems learn and generalize
- Developing techniques for scalable oversight and review
- Creating AI systems that are transparent and interpretable
- Training AI systems to follow safe processes instead of pursuing outcomes
- Analyzing potential dangerous failure modes and how to prevent them
- Evaluating societal impacts to guide policy and research
