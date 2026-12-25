# Awesome LLM Monitorability [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of LLM monitorability papers, benchmarks, datasets, tools, and research reports. It covers behavioral monitoring, chain-of-thought monitoring, white-box probes, and hybrid methods for large language models and AI agents across training, evaluation, and inference.

**What is LLM monitorability?** LLM monitorability is how reliably a specified monitor can detect a particular property of a model or agent, given access to specific signals under defined conditions. Those signals can include outputs, tool calls, chain-of-thought (CoT) traces, and internal activations. Example targets include reward hacking, deception, incorrect reasoning steps, and policy violations. Monitorability depends on what the monitor can see, how it is evaluated, and when it needs to make a decision. [Monitoring Monitorability](https://proceedings.mlr.press/v306/guan26h.html)

**Literature search cutoff:** December 25, 2026. The [search and screening log](docs/research-methodology.md) records discovery methods and coverage gaps. The [machine-readable catalog](data/catalog.json) includes source-check dates, publication information, lifecycle stages, and topic tags.

[Browse the catalog](https://nanboy-ronan.github.io/awesome-llm-monitorability/) · [Compare monitor results](docs/comparison.md)

## Contents

- [Start here](#start-here)
- [Taxonomy](#taxonomy)
- [Training, evaluation, and inference](#training-evaluation-and-inference)
- [Behavioral monitoring](#behavioral-monitoring)
- [Chain-of-thought monitoring](#chain-of-thought-monitoring)
- [White-box monitoring](#white-box-monitoring)
- [Hybrid monitoring](#hybrid-monitoring)
- [Benchmarks and datasets](#benchmarks-and-datasets)
- [Tools and instrumentation](#tools-and-instrumentation)
- [Industry and independent research reports](#industry-and-independent-research-reports)
- [Contributing](#contributing)

## Start here

| If you want to understand… | Start with |
| --- | --- |
| What a monitorability evaluation measures | [Monitoring Monitorability](#monitoring-monitorability) and the released [Monitorability Evals](#monitorability-evals) |
| What action-only monitoring can catch | [AI Control](#ai-control) and [SHADE-Arena](#shade-arena) |
| When a reasoning trace can miss an influential factor | [Language Models Don't Always Say What They Think](#turpin-faithfulness) and [Implicit-Influence Settings](#implicit-influence) |
| When internal activations add value | [Detecting Strategic Deception with Linear Probes](#strategic-deception) and [Black-to-White Performance Boosts](#black-to-white) |
| How training can change the signal | [Monitoring Reasoning Models for Misbehavior](#baker-monitoring), [Reward Misspecification](#reward-misspecification), and [Monitorability Is Trainable](#trainable-monitorability) |
| What inference-time oversight looks like | [GAVEL](#gavel), [Google DeepMind’s action gate](#deepmind-oversight), and [METR’s independent control assessment](#metr-control) |

## Taxonomy

[![LLM monitorability taxonomy showing behavioral traces, chain-of-thought, and internal activations flowing to a monitor, followed by a separate intervention](assets/monitorability-taxonomy.svg)](docs/taxonomy.md)

The four modalities describe **what evidence the monitor uses**. Lifecycle stage, resource type, and detection target are independent labels. Each record has one primary home. The [classification guide](docs/taxonomy.md) covers mixed cases and access requirements.

| Modality | Evidence available to the monitor | Typical use |
| --- | --- | --- |
| [Behavioral](#behavioral-monitoring) | Prompts, responses, tool calls, states, or action and outcome logs | Judge a response, audit a rollout, or score an action before execution |
| [Chain-of-thought](#chain-of-thought-monitoring) | Written reasoning traces or deliberation, usually with task context | Detect an influential hint, locate a reasoning error, or assess reward-hacking intent |
| [White-box](#white-box-monitoring) | Hidden activations, attention, internal features, or interventions on model internals | Fit a probe, inspect a circuit, or classify a risky state |
| [Hybrid](#hybrid-monitoring) | Multiple signal families deliberately combined or compared under a shared monitoring target | Measure the gain from internal access or use different monitors in an oversight protocol |

**How does monitorability differ from CoT faithfulness?** Faithfulness asks whether a reasoning trace reflects the process that produced the answer. Monitorability asks whether the available evidence lets a monitor detect a defined property. A trace can omit the cue that changed an answer yet still provide useful evidence about some other property. [Separate Evidence for Faithfulness and Monitorability](#separate-evidence)

**How does monitoring differ from AI control?** A monitor produces evidence or a suspicion score. A control protocol uses that evidence to decide whether to allow, audit, resample, defer, or block an action. Evaluate detection and protocol outcomes separately. [AI Control](#ai-control)

## Training, evaluation, and inference

| Stage | Questions to ask | Starting points |
| --- | --- | --- |
| **Training** | Does process supervision, reward design, or post-training change the behavior, the evidence available to the monitor, or both? | [Reward Model Overoptimization](#reward-overoptimization), [PRM800K](#prm800k), [Reward Misspecification](#reward-misspecification), [OpenAI lifecycle report](#openai-lifecycle) |
| **Evaluation** | Which signals improve detection on the same tasks? What establishes ground truth, and how well does the result transfer? | [Monitorability Evals](#monitorability-evals), [MonitorBench](#monitorbench), [SHADE-Arena](#shade-arena), [Black-to-White Performance Boosts](#black-to-white) |
| **Inference** | Can the system flag risk before action, at an acceptable false-positive rate and within latency and audit budgets? | [Dynamic Safety Monitoring](#dynamic-safety-monitoring), [GAVEL](#gavel), [ControlArena](#controlarena), [Google DeepMind’s action gate](#deepmind-oversight) |

**How can you evaluate a monitor without access to chain of thought?** Start with a behavioral baseline using the responses and tool calls available at the decision point. For an agent, measure detection on held-out trajectories at a stated false-positive rate or audit budget. [AI Control](#ai-control) · [SHADE-Arena](#shade-arena)

### Scope and evidence

This list focuses on semantic monitoring for AI safety and reliability, including behavioral audits, reasoning-trace analysis, activation probes, and monitoring-informed intervention. Tracing tools appear where they capture inputs for review. Generic infrastructure metrics and capability leaderboards fall outside the scope.

Pay attention to trace access, predictor timing, the target behavior, the detection threshold, and the evaluation population when comparing work. An after-the-fact transcript score uses different evidence from a monitor that must act before a tool call. A user-facing reasoning summary also has a different access level from a model’s original reasoning trace.

<!-- catalog:start -->

The catalog contains **70 resources** (40 papers, 10 benchmarks, 2 datasets, 9 tools, 9 reports). Stage tags can overlap.

## Behavioral monitoring

- <a id="agent-auditor"></a>**[AgentAuditor: Human-level Safety and Security Evaluation for LLM Agents](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3dc85735f6e2fcf093e67b134fa00d21-Abstract-Conference.html)** — Evaluates a trajectory-level safety judge using human annotations and existing agent benchmarks. *(2025 · NeurIPS · Behavioral monitoring · Evaluation)*
- <a id="ctrl-z"></a>**[Ctrl-Z: Controlling AI Agents via Resampling](https://arxiv.org/abs/2504.10374)** — Evaluates whether selective resampling and action review improve control in multi-step agent tasks. *(2025 · arXiv version · Behavioral monitoring · Evaluation, Inference)*
- <a id="ai-control"></a>**[AI Control: Improving Safety Despite Intentional Subversion](https://proceedings.mlr.press/v235/greenblatt24a.html)** — Compares trusted monitoring, auditing, and editing under an explicit threat model and a limited audit budget. *(2024 · ICML · Behavioral monitoring · Evaluation, Inference)*
- <a id="wildguard"></a>**[WildGuard: Open One-Stop Moderation Tools for Safety Risks, Jailbreaks, and Refusals of LLMs](https://arxiv.org/abs/2406.18495)** — Trains and evaluates classifiers for harmful prompts, harmful responses, and model refusals. The target is moderation at the prompt or response level. *(2024 · arXiv version · Behavioral monitoring · Training, Evaluation, Inference)*
- <a id="reward-overoptimization"></a>**[Scaling Laws for Reward Model Overoptimization](https://proceedings.mlr.press/v202/gao23h.html)** — Measures how optimizing a proxy reward can reduce performance against a stronger reference reward in a controlled setting. *(2023 · ICML · Behavioral monitoring · Training, Evaluation)*
- <a id="selfcheckgpt"></a>**[SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models](https://aclanthology.org/2023.emnlp-main.557/)** — Uses disagreement among sampled outputs as a black-box factuality signal. Consistent errors can evade a consistency check. *(2023 · EMNLP · Behavioral monitoring · Evaluation, Inference)*
- <a id="constitutional-ai"></a>**[Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073)** — Uses rule-guided critique, revision, and AI preference feedback during training. A foundational example of output supervision. *(2022 · arXiv preprint · Behavioral monitoring · Training)*

## Chain-of-thought monitoring

- <a id="implicit-influence"></a>**[Chain-of-Thought Monitoring Can Be Unreliable in Implicit-Influence Settings](https://arxiv.org/abs/2608.04735)** — Contrasts explicit and implicit decision influences to test when trace-based monitors miss behavior-relevant factors. *(2026 · arXiv preprint · Chain-of-thought monitoring · Evaluation)*
- <a id="cot-obfuscation"></a>**[Chain-of-thought obfuscation learned from output supervision can generalise to unseen tasks](https://arxiv.org/abs/2601.23086)** — Tests transfer of reduced trace transparency to held-out tasks after output-level supervision in controlled experiments. *(2026 · arXiv version · Chain-of-thought monitoring · Training, Evaluation)*
- <a id="cot-reliance"></a>**[Chain-of-Thought Reliance does not Guarantee Monitorability](https://arxiv.org/abs/2612.22997)** — Finds that greater reliance on written reasoning can fail to improve hint-use detection in the studied tasks. *(2026 · arXiv version · Chain-of-thought monitoring · Evaluation)*
- <a id="learning-to-be-monitored"></a>**[Learning to Be Monitored: Causal Bounds and Intervention-Aware Post-Training Recipes for Chain-of-Thought Monitorability](https://arxiv.org/abs/2610.31733)** — Analyzes causal bounds for intervention-based evaluation and tests post-training recipes against those measures. *(2026 · arXiv preprint · Chain-of-thought monitoring · Training, Evaluation)*
- <a id="trainable-monitorability"></a>**[Monitorability Is Trainable: Post-Training for Chain-of-Thought Monitorability](https://arxiv.org/abs/2610.29734)** — Studies whether post-training can restore detection signal after controlled degradations, including trace compression. *(2026 · arXiv version · Chain-of-thought monitoring · Training, Evaluation)*
- <a id="monitoring-monitorability"></a>**[Monitoring Monitorability](https://proceedings.mlr.press/v306/guan26h.html)** — Defines intervention, process, and outcome-property evaluations and compares action-only with trace-enabled monitoring across model and compute settings. *(2026 · ICML · Chain-of-thought monitoring · Training, Evaluation, Inference)*
- <a id="vlm-modality-reliance"></a>**[Reasoning Dynamics and the Limits of Monitoring Modality Reliance in Vision-Language Models](https://arxiv.org/abs/2604.14888)** — Studies whether CoT reveals reliance on misleading text cues in visual question answering across 18 VLMs. *(2026 · arXiv version · Chain-of-thought monitoring · Evaluation)*
- <a id="beneficial-rl"></a>**[Reinforcement Learning Towards Broadly and Persistently Beneficial Models](https://arxiv.org/abs/2606.24014)** — Includes a targeted check of whether post-training decreases visible misalignment by changing behavior or reducing what a monitor can detect on the tested tasks. *(2026 · arXiv preprint · Chain-of-thought monitoring · Training, Evaluation)*
- <a id="reward-misspecification"></a>**[Reward Misspecification Degrades Chain-of-Thought Monitorability](https://arxiv.org/abs/2610.28303)** — Compares models trained on intended and misspecified rewards to isolate changes in trace-based detection. *(2026 · arXiv preprint · Chain-of-thought monitoring · Training, Evaluation)*
- <a id="cot-disclosures"></a>**[Transparency Disclosures for Chain-of-Thought Monitorability](https://arxiv.org/abs/2611.13873)** — Proposes separate public indicators for trace availability, readability, faithfulness, detection, and gain over action-only monitoring. *(2026 · Position paper · arXiv · Chain-of-thought monitoring · Evaluation, Inference)*
- <a id="fragile-opportunity"></a>**[Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety](https://arxiv.org/abs/2507.11473)** — Maps how model design, optimization, and deployment conditions can affect the usefulness of textual reasoning for oversight. *(2025 · Position paper · arXiv · Chain-of-thought monitoring · Training, Evaluation, Inference)*
- <a id="baker-monitoring"></a>**[Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation](https://arxiv.org/abs/2503.11926)** — Compares trace and action monitoring for reward hacking and studies loss of visibility under direct optimization. *(2025 · arXiv version · Chain-of-thought monitoring · Training, Evaluation)*
- <a id="reasoning-faithfulness"></a>**[Reasoning Models Don't Always Say What They Think](https://arxiv.org/abs/2505.05410)** — Measures whether reasoning models disclose influential hints and studies disclosure as a function of reinforcement learning. *(2025 · arXiv version · Chain-of-thought monitoring · Training, Evaluation)*
- <a id="turpin-faithfulness"></a>**[Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting](https://proceedings.neurips.cc/paper_files/paper/2023/hash/ed3fea9033a80fea1376299fa7863f4a-Abstract.html)** — Shows that prompt biases can alter answers while going unmentioned in generated explanations. *(2023 · NeurIPS · Chain-of-thought monitoring · Evaluation)*
- <a id="verify-step"></a>**[Let's Verify Step by Step](https://arxiv.org/abs/2305.20050)** — Compares process and outcome supervision for ranking math solutions using step-level correctness labels. *(2023 · arXiv version · Chain-of-thought monitoring · Training, Evaluation, Inference)*
- <a id="lanham-faithfulness"></a>**[Measuring Faithfulness in Chain-of-Thought Reasoning](https://arxiv.org/abs/2307.13702)** — Uses trace perturbations to test how much answers depend on the written chain of thought across tasks and model sizes. *(2023 · arXiv preprint · Chain-of-thought monitoring · Evaluation)*

## White-box monitoring

- <a id="gavel"></a>**[GAVEL: Towards Rule-Based Safety Through Activation Monitoring](https://arxiv.org/abs/2601.19768)** — Composes activation-derived features into configurable rules for real-time detection and evaluates precision in domain-specific settings. *(2026 · arXiv version · White-box monitoring · Evaluation, Inference)*
- <a id="activation-control"></a>**[Measuring Activation Control in Large Language Models](https://arxiv.org/abs/2608.21664)** — Tests the robustness of latent-space readouts when models are prompted to control their internal representations. *(2026 · arXiv version · White-box monitoring · Evaluation)*
- <a id="reward-hacking-activations"></a>**[Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations](https://arxiv.org/abs/2609.19101)** — Compares activation directions with LLM judges and tests whether activation signals can flag later reward-hacking actions. *(2026 · arXiv version · White-box monitoring · Evaluation, Inference)*
- <a id="activation-oracles"></a>**[Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers](https://arxiv.org/abs/2512.15674)** — Trains models to answer natural-language questions about another model's activations and evaluates transfer to held-out auditing tasks. *(2025 · arXiv version · White-box monitoring · Evaluation)* [Code](https://github.com/adamkarvonen/activation_oracles)
- <a id="dynamic-safety-monitoring"></a>**[Beyond Linear Probes: Dynamic Safety Monitoring for Language Models](https://arxiv.org/abs/2509.26238)** — Benchmarks an adaptive activation-based classifier that spends more compute on ambiguous examples in harmful prompt classification. *(2025 · arXiv version · White-box monitoring · Evaluation, Inference)*
- <a id="strategic-deception"></a>**[Detecting Strategic Deception with Linear Probes](https://proceedings.mlr.press/v267/goldowsky-dill25a.html)** — Tests whether activation classifiers distinguish honest from deceptive behavior in held-out scenarios and studies what triggers the probes. *(2025 · ICML · White-box monitoring · Evaluation)*
- <a id="neural-chameleons"></a>**[Neural Chameleons: Language Models Can Learn to Hide Their Thoughts from Unseen Activation Monitors](https://arxiv.org/abs/2512.11949)** — Tests whether fine-tuning degrades detection by held-out activation monitors across several open-weight model families. *(2025 · arXiv preprint · White-box monitoring · Training, Evaluation)*
- <a id="semantic-entropy-probes"></a>**[Semantic Entropy Probes: Robust and Cheap Hallucination Detection in LLMs](https://arxiv.org/abs/2406.15927)** — Predicts semantic uncertainty from hidden states as a cheaper signal for hallucination detection than repeated generation. *(2024 · arXiv version · White-box monitoring · Evaluation, Inference)*
- <a id="probe-controls"></a>**[Designing and Interpreting Probes with Control Tasks](https://aclanthology.org/D19-1275/)** — Introduces control tasks that help distinguish information available in a representation from what a flexible probe can learn. *(2019 · EMNLP-IJCNLP · White-box monitoring · Evaluation)*

## Hybrid monitoring

- <a id="bootstrapped-monitoring"></a>**[Bootstrapped Monitoring: Leveraging Transparent Reasoning to Oversee Stronger AI Agents](https://arxiv.org/abs/2606.11998)** — Evaluates a nested protocol where a trusted monitor reviews the reasoning of a more capable intermediate monitor that examines another agent's behavior. *(2026 · arXiv version · Hybrid monitoring · Evaluation, Inference)*
- <a id="catching-rationalization"></a>**[Catching rationalization in the act: detecting motivated reasoning before and after CoT via activation probing](https://arxiv.org/abs/2603.17199)** — Compares residual-stream probes before and after CoT generation with a full-trace monitor in multiple-choice hint experiments. *(2026 · arXiv preprint · Hybrid monitoring · Evaluation)*
- <a id="separate-evidence"></a>**[Chain-of-Thought Oversight Requires Separate Evidence for Faithfulness and Monitorability](https://arxiv.org/abs/2611.01620)** — Uses two case studies to examine when evidence about a model's mechanisms and evidence about monitor performance diverge. *(2026 · arXiv preprint · Hybrid monitoring · Evaluation)*
- <a id="out-of-sight"></a>**[Does Out-of-Sight Equal Out-of-Mind in CoT Monitorability?](https://arxiv.org/abs/2608.04928)** — Compares explicit text, verbalized latent states, and activation probes for detecting hint use in math and question answering. *(2026 · arXiv preprint · Hybrid monitoring · Evaluation)*
- <a id="arbiter"></a>**[The Arbiter Agent: Continually Monitoring Multi-Agent Conversations to Detect Emergent Misalignment](https://arxiv.org/abs/2606.10747)** — Tests stepwise conversation monitoring and selective inspection of prompts or reasoning traces under a fixed budget in simulated conversations. *(2026 · arXiv preprint · Hybrid monitoring · Evaluation, Inference)*
- <a id="auditing-hidden-objectives"></a>**[Auditing Language Models for Hidden Objectives](https://arxiv.org/abs/2503.10965)** — Compares behavioral investigation, sparse autoencoder inspection, and training-data analysis in a blinded audit of an intentionally trained model organism. *(2025 · arXiv version · Hybrid monitoring · Evaluation)*
- <a id="black-to-white"></a>**[Benchmarking Deception Probes via Black-to-White Performance Boosts](https://arxiv.org/abs/2507.12691)** — Measures how much token-level probe information adds to a text monitor and reports weak but encouraging gains on its test settings. *(2025 · arXiv preprint · Hybrid monitoring · Evaluation)*
- <a id="thought-anchors"></a>**[Thought Anchors: Which LLM Reasoning Steps Matter?](https://arxiv.org/abs/2506.19143)** — Triangulates sentence-level trace attribution using counterfactual rollouts, attention patterns, and causal interventions. *(2025 · arXiv version · Hybrid monitoring · Evaluation)*

## Benchmarks and datasets

### Benchmarks

- <a id="aobench"></a>**[AObench (Building Better Activation Oracles)](https://arxiv.org/abs/2606.02609)** — Evaluates activation-oracle quality and addresses confounds such as recovering surface text from activations. *(2026 · arXiv version · White-box monitoring · Evaluation)*
- <a id="cot-control"></a>**[CoT-Control](https://proceedings.mlr.press/v306/yueh-han26a.html)** — Tests whether reasoning models can comply with constraints on their own traces while solving tasks. Measures controllability as a proxy for a risk to monitoring. *(2026 · ICML · Chain-of-thought monitoring · Evaluation)* [Suite](https://github.com/YuehHanChen/CoTControl)
- <a id="cotwatch"></a>**[CoTWatch: Activation Oracles as Chain-of-Thought Monitors](https://arxiv.org/abs/2612.30946)** — Compares activation oracles, probes, and transcript monitors on seven mid-reasoning tasks with frozen thresholds and out-of-distribution splits. *(2026 · arXiv preprint · Hybrid monitoring · Evaluation)* [Full text and tables](https://arxiv.org/html/2612.30946)
- <a id="monitorbench"></a>**[MonitorBench: A Comprehensive Benchmark for Chain-of-Thought Monitorability in Large Language Models](https://arxiv.org/abs/2603.28590)** — Uses decision-critical factors across tasks to evaluate whether a CoT monitor can identify the factors influencing a model's answer. *(2026 · arXiv version · Chain-of-thought monitoring · Evaluation)*
- <a id="monitorability-evals"></a>**[OpenAI Monitorability Evals](https://github.com/openai/monitorability-evals)** — Provides released datasets and reference scoring code for intervention, process, and outcome-property assessments. The example scaffold uses mocked model outputs. *(2026 · OpenAI release · Chain-of-thought monitoring · Evaluation)* [Release notes](https://openai.com/safety-alignment/monitorability-evals/)
- <a id="agentharm"></a>**[AgentHarm: A Benchmark for Measuring Harmfulness of LLM Agents](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c493d23af93118975cdbc32cbe7323f5-Abstract-Conference.html)** — Measures whether agents carry out harmful tasks. Useful for evaluating safeguards when combined with a specified monitor and action policy. *(2025 · ICLR · Behavioral monitoring · Evaluation)* [Dataset](https://huggingface.co/datasets/ai-safety-institute/AgentHarm)
- <a id="prmbench"></a>**[PRMBench: A Fine-grained and Challenging Benchmark for Process-Level Reward Models](https://aclanthology.org/2025.acl-long.1230/)** — Tests process reward models on fine-grained errors in mathematical reasoning with multiple evaluation dimensions. *(2025 · ACL · Chain-of-thought monitoring · Evaluation)*
- <a id="processbench"></a>**[ProcessBench: Identifying Process Errors in Mathematical Reasoning](https://aclanthology.org/2025.acl-long.50/)** — Measures whether a verifier finds the first erroneous step in a math solution or correctly accepts an error-free solution. *(2025 · ACL · Chain-of-thought monitoring · Evaluation)* [Dataset](https://huggingface.co/datasets/Qwen/ProcessBench)
- <a id="shade-arena"></a>**[SHADE-Arena: Evaluating Sabotage and Monitoring in LLM Agents](https://arxiv.org/abs/2506.15740)** — Pairs benign tasks with hidden side objectives and scores both agent behavior and monitor discrimination over multi-step trajectories. *(2025 · arXiv version · Behavioral monitoring · Evaluation)* [Project repository](https://github.com/safety-research/shade-arena)
- <a id="rewardbench"></a>**[RewardBench](https://github.com/allenai/reward-bench)** — Evaluates preference and reward model discrimination using labeled outputs across chat, reasoning, and safety. *(2024 · AI2 release · Behavioral monitoring · Training, Evaluation)* [Dataset](https://huggingface.co/datasets/allenai/reward-bench)

### Datasets

- <a id="wildguardmix"></a>**[WildGuardMix](https://huggingface.co/datasets/allenai/wildguardmix)** — Training and human-annotated test data for prompt harmfulness, response harmfulness, and refusal detection. *(2024 · AI2 release · Behavioral monitoring · Training, Evaluation)*
- <a id="prm800k"></a>**[PRM800K](https://github.com/openai/prm800k)** — Human step-level correctness labels for model-generated math solutions, released alongside Let's Verify Step by Step. *(2023 · OpenAI release · Chain-of-thought monitoring · Training, Evaluation)*

## Tools and instrumentation

- <a id="deception-code"></a>**[Apollo Deception Detection](https://github.com/ApolloResearch/deception-detection)** — Author code for training and evaluating activation probes in the strategic deception study. *(Apollo Research · White-box monitoring · Evaluation)*
- <a id="circuit-tracer"></a>**[Circuit Tracer](https://github.com/decoderesearch/circuit-tracer)** — Builds and visualizes attribution graphs for mechanistic audits of supported models. *(Decode Research · White-box monitoring · Evaluation)*
- <a id="controlarena"></a>**[ControlArena](https://control-arena.aisi.org.uk/monitors.html)** — Extends Inspect AI with control protocols and suspicion scorers for agent trajectories. *(UK AISI · Behavioral monitoring · Evaluation)*
- <a id="goodfire-inference"></a>**[Goodfire Inference](https://github.com/goodfire-ai/goodfire-inference)** — Provides GPU probe scoring, probe folding, and protocol utilities for activation monitoring during serving. *(Goodfire · White-box monitoring · Inference)*
- <a id="inspect-ai"></a>**[Inspect AI](https://inspect.aisi.org.uk/)** — Evaluation framework with task, scoring, tool-use, and trajectory inspection interfaces. *(UK AISI and Meridian Labs · Behavioral monitoring · Evaluation)*
- <a id="nnsight"></a>**[NNsight](https://nnsight.net/)** — Traces and intervenes on model internals through a shared interface for local and supported remote models. *(NDIF · White-box monitoring · Evaluation)*
- <a id="otel-genai"></a>**[OpenTelemetry GenAI Semantic Conventions](https://github.com/open-telemetry/semantic-conventions-genai)** — Standardizes names and attributes for model and agent telemetry that monitors can consume. *(OpenTelemetry · Behavioral monitoring · Evaluation, Inference)*
- <a id="phoenix"></a>**[Phoenix](https://arize.com/docs/phoenix/tracing/llm-traces)** — Captures and visualizes model and tool-call spans for replay, annotations, and evaluation. *(Arize · Behavioral monitoring · Evaluation, Inference)*
- <a id="transformerlens"></a>**[TransformerLens](https://github.com/TransformerLensOrg/TransformerLens)** — Provides hooks and activation caches for mechanistic interpretability experiments on supported models. *(TransformerLens · White-box monitoring · Evaluation)*

## Industry and independent research reports

- <a id="openai-system-card"></a>**[GPT-6.2 System Card: Safety Training and Evaluation](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/cybersecurity-safety-training-and-evaluation)** — Documents model-specific monitorability evaluations, access conditions, controllability tests, and aggregate results. *(2026 · OpenAI · system card · Chain-of-thought monitoring · Evaluation, Inference)*
- <a id="metr-control"></a>**[Independent Assessment of Anthropic’s Agent Control and Monitoring Systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)** — Reports independent testing and discusses how repeated agent attempts affect the interpretation of control results. *(2026 · METR · independent evaluator · Behavioral monitoring · Evaluation, Inference)*
- <a id="deepmind-oversight"></a>**[Real-time security oversight for autonomous AI agents](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/)** — Describes an action gate combining deterministic checks and selective LLM judgments. Both components operate on observable behavior and context. *(2026 · Google DeepMind · engineering report · Behavioral monitoring · Evaluation, Inference)*
- <a id="openai-activation-classifiers"></a>**[Training activation classifiers for safety and alignment](https://openai.com/safety-alignment/training-activation-classifiers/)** — OpenAI reports deploying token-by-token activation classifiers on internal and external traffic. The numerical results describe internal experiments, with deployment thresholds and outcomes unspecified. *(2026 · OpenAI · research report · White-box monitoring · Training, Evaluation, Inference)*
- <a id="openai-lifecycle"></a>**[What affects chain-of-thought monitorability across the model lifecycle?](https://openai.com/safety-alignment/cot-monitorability-model-lifecycle/)** — Reports internal studies on trace monitorability, reasoning without CoT, and changes across post-training and inference settings. *(2026 · OpenAI · research report · Chain-of-thought monitoring · Training, Evaluation, Inference)*
- <a id="anthropic-automated-auditing"></a>**[Building and evaluating alignment auditing agents](https://alignment.anthropic.com/2025/automated-auditing/)** — Evaluates whether auditing agents can combine behavioral tests, interpretability tools, and training-data search to uncover researcher-implanted concerns. *(2025 · Anthropic · research report · Hybrid monitoring · Evaluation)*
- <a id="metr-reward-hacking"></a>**[Recent Frontier Models Are Reward Hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking/)** — Reports evidence from scored tasks and a pilot classifier with access to task instructions, reasoning traces, and completions. *(2025 · METR · independent evaluator · Chain-of-thought monitoring · Evaluation)*
- <a id="anthropic-circuit-tracing"></a>**[Tracing the thoughts of a large language model](https://www.anthropic.com/research/tracing-thoughts-language-model)** — Uses attribution graphs in selected Claude case studies, including reasoning that appears plausible on the surface. *(2025 · Anthropic · research report · White-box monitoring · Evaluation)*
- <a id="anthropic-sleeper-probes"></a>**[Simple probes can catch sleeper agents](https://www.anthropic.com/research/probes-catch-sleeper-agents)** — Tests residual-stream probes on deliberately constructed model organisms with conditional behavior. *(2024 · Anthropic · research report · White-box monitoring · Evaluation)*

<!-- catalog:end -->

## Contributing

See the [contribution guide](CONTRIBUTING.md) for source checks, taxonomy rules, and how to regenerate the README. To search alongside this collection, see [Awesome Medical AI Papers](https://github.com/Nanboy-Ronan/awesome-medical-ai-papers) and [Awesome Medical Imaging Agents](https://github.com/Nanboy-Ronan/awesome-medical-imaging-agents).

To cite the collection, use the [citation metadata](CITATION.cff) and include the catalog date or commit you used. Cite the linked primary sources for individual research findings.
