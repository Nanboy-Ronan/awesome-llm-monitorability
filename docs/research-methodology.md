# Initial literature search on LLM monitorability

Search and screening snapshot dated **2026-12-25**. This was a scoping search for a curated research directory. It aimed to cover each major monitoring signal and lifecycle stage, including work filed under adjacent terminology. The [catalog](../data/catalog.json) records the sources accepted for this release.

## Repository patterns reviewed

| Sister repository | Practices carried into this collection |
| --- | --- |
| [Awesome Medical AI Papers](https://github.com/Nanboy-Ronan/awesome-medical-ai-papers) | Reviewed inclusion, preference for proceedings, an explicit distinction between screened and pending material, and structured metadata alongside browsing pages. |
| [Awesome Medical Imaging Agents](https://github.com/Nanboy-Ronan/awesome-medical-imaging-agents) | One primary home per work, independent tags for overlapping themes, a short reading path, maintenance instructions, and generated-index checks in CI. |

This repository uses a JSON catalog with one generated README section. The definitions, reading paths, and contribution guidance are maintained in Markdown. The README starts with a direct definition, descriptive headings, and stable anchors. Each entry pairs a short factual description with a primary source. The JSON includes the information needed to filter by stage, type, modality, and topic.

## Discovery coverage

Searches used general web discovery and arXiv-focused full-text literature discovery. Candidate records were traced to official proceedings, author or institutional reports, repository documentation, and dataset cards. Related work and artifact links were followed from seed sources where useful. The table groups representative query terms by research question.

| Research question | Discovery terms and trails | Example primary records |
| --- | --- | --- |
| How do we evaluate behavioral monitors? | `AI control`, `trusted monitoring`, `agent trajectory`, `audit budget`, `runtime oversight`, `SHADE-Arena`, `AgentAuditor`, `reward model overoptimization` | [AI Control](https://proceedings.mlr.press/v235/greenblatt24a.html), [SHADE-Arena](https://arxiv.org/abs/2506.15740), [AgentAuditor](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3dc85735f6e2fcf093e67b134fa00d21-Abstract-Conference.html) |
| When does written reasoning help a monitor? | `chain of thought monitorability`, `faithfulness`, `implicit influence`, `CoT controllability`, `MonitorBench`, `process supervision`, `process reward model` | [Monitoring Monitorability](https://proceedings.mlr.press/v306/guan26h.html), [Implicit-Influence Settings](https://arxiv.org/abs/2608.04735), [ProcessBench](https://aclanthology.org/2025.acl-long.50/) |
| What can model internals reveal? | `activation probe`, `strategic deception`, `semantic entropy probes`, `activation oracles`, `activation monitoring`, `dynamic safety monitoring`, `GAVEL` | [Strategic Deception](https://proceedings.mlr.press/v267/goldowsky-dill25a.html), [Semantic Entropy Probes](https://arxiv.org/abs/2406.15927), [GAVEL](https://arxiv.org/abs/2601.19768) |
| When do signals complement each other? | `hybrid LLM monitoring`, `black-to-white`, `thought anchors`, `latent reasoning monitorability`, `alignment audit`, `bootstrapped monitoring` | [Black-to-White Performance Boosts](https://arxiv.org/abs/2507.12691), [Auditing Hidden Objectives](https://arxiv.org/abs/2503.10965), [Out-of-Sight](https://arxiv.org/abs/2608.04928) |
| Does the signal survive training and changes in inference? | `CoT monitorability model lifecycle`, `RL reward misspecification`, `post-training monitorability`, `inference compute`, `control monitoring system card`, `agent action gate` | [Reward Misspecification](https://arxiv.org/abs/2610.28303), [Monitorability Is Trainable](https://arxiv.org/abs/2610.29734), [OpenAI’s lifecycle report](https://openai.com/safety-alignment/cot-monitorability-model-lifecycle/), [METR’s control assessment](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) |

These searches surfaced sources from archival ML and NLP venues, arXiv, and first-party releases from AI2, Anthropic, Apollo Research, Google DeepMind, OpenAI, UK AISI, and METR. The earliest entry is a 2019 methodological reference for validating probes. The collection emphasizes work from 2023–2026 and includes training, evaluation, and inference labels throughout.

## Screening and verification

- **Relevance.** Included work measures a defined target behavior, studies how available evidence changes, tests a detection or intervention protocol, or provides a reusable artifact for those tasks.
- **Source check.** Checked source identity and description against an official landing page, abstract, project documentation, or release. Checked supporting links separately when included. A paper marked *arXiv version* is cited through arXiv, with its first-posted year. An archival record uses its conference year. Tool entries can be undated.
- **Distinct records.** Proceedings, preprints, and explanatory posts for the same work generally share one canonical record. A research work and a release can both appear when they support different tasks, such as studying methods and downloading evaluation data.
- **Scope screen.** Excluded generic platform telemetry, ordinary capability evaluations without a monitoring use case, unsupported commentary, and broad interpretability papers without a concrete connection to detection or auditing.
- **Evidence level.** Source browsing verifies the resource and the stated contribution. Results remain author- or evaluator-reported. This release did not install tools, execute benchmark suites, or reproduce experiments.

## Coverage limits

Search results depend on indexing and terminology. This snapshot lacks an exhaustive database export, independent dual screening, and private model logs. Public work is heavier on offline evaluation and textual reasoning than on longitudinal production monitoring, training-time white-box monitoring, and matched comparisons of hybrid methods at deployment thresholds. Reported detection rates across papers are sensitive to target prevalence, access, label definitions, and the operating threshold. The collection avoids a single cross-study ranking.

## December 26, 2026 update

This targeted arXiv search screened 83 additional abstracts and selected 80 records. Search terms included *activation monitor staleness*, *portable white-box monitoring*, *deception probes*, *evaluation awareness*, *reward hacking during RL*, *transcript versus activation monitoring*, *multimodal hallucination detection*, *agent trajectory monitoring*, and *process verification*. The screen excluded a steering benchmark, a general hallucination survey, and a broad governance framework to prioritize detection experiments. Each added entry links to its arXiv record and uses the submission year. Selection reflects abstract-level review. Model-type tags describe the study setting. Organization and linked-artifact filters cover only records with explicit metadata.
