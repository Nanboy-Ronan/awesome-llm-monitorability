# LLM monitorability taxonomy

Classify each resource by the evidence used to observe a target model, the lifecycle stage studied, the property being detected, and the resource type. A primary classification determines where a paper appears. The other fields support filtering and cross-reference. The [JSON catalog](../data/catalog.json) is the source of truth for resource records.

## Monitoring modality

| Catalog value | Evidence and decision rule |
| --- | --- |
| `behavioral` | The monitor uses inputs, final responses, repeated outputs, tool calls, environment state, or outputs from deterministic checks on those artifacts. An action gate that combines rules and an LLM judge is still behavioral when both inspect behavioral evidence. |
| `cot` | Written intermediate reasoning is the contribution’s focus. Record the actual access level when it matters: raw trace, visible deliberation, summary, regenerated explanation, or withheld trace. An action-only baseline by itself does not make a CoT study hybrid. |
| `white-box` | The core method reads or intervenes on hidden states, activations, attention, or other model internals. An activation oracle belongs here when it expresses an internal signal in natural language. |
| `hybrid` | Multiple signal families are central to the design or research question. Examples include adding activation scores to a transcript judge, comparing latent and textual monitoring, and having a second monitor inspect a first monitor’s reasoning about agent actions. |

Provider-exposed token probabilities sit between text-only access and full internal access. Describe them explicitly when used, and classify by the method’s main evidence. For example, output probabilities alone are behavioral with score access. Split distinct artifacts into separate records only when they serve different purposes, such as a process supervision paper and its downloadable dataset.

## Lifecycle stage

| Catalog value | Use when |
| --- | --- |
| `training` | Work studies pretraining or post-training effects, training-time checks, process or outcome supervision, or provides training data. Routine fitting of a probe does not automatically qualify. |
| `evaluation` | Work tests detection, faithfulness, judge validity, or control under a specified offline or simulated setting, or provides resources for those tests. |
| `inference` | Work studies or implements monitoring during generation, action selection, or deployed serving, including offline experiments with evidence available at a particular decision point. Check the summary and primary source for evidence of actual deployment. |

Stages overlap. If a paper evaluates an action gate against held-out rollouts under pre-action access, both evaluation and inference can apply. If it reads complete transcripts to score past events, use evaluation. An operational tool may span evaluation and inference when it supports both replay and live capture.

## Detection targets and resource types

Use topic tags for concepts readers will filter on, such as `reward-hacking`, `deception`, `faithfulness`, `moderation`, `hallucination`, and `process-supervision`. Tags such as `probes`, `agent-control`, and `observability` identify methods and applications that span detection targets.

| Type | Inclusion rule |
| --- | --- |
| `paper` | A primary research paper or position paper. Use the archival year if linked to proceedings, or the first posting year if linking an arXiv version. |
| `benchmark` | A named evaluation suite, with an identifiable target and a protocol or scoring rule. Supply the canonical paper or project link and add the artifact link when checked. |
| `dataset` | Downloadable or documented data that can be used to train or test a monitor. |
| `tool` | Code or a documented framework for capturing evidence, evaluating monitors, or auditing systems. |
| `report` | A first-party research report, system card, engineering report, or public independent evaluation. Identify the reporting organization. |

## Evidence to record in comparative reviews

For comparisons, identify the target model, monitor model or rule, inputs, intervention timing, ground-truth source, and whether alternatives saw the same task instances. Report denominators and the operating point when available, such as recall at a false-positive rate or under a fixed audit budget. Separate predictive metrics from outcomes after taking action. For low-prevalence targets, precision and audit workload can change even at the same recall and false-positive rate.

Name task families, access differences, and the strength of any causal claim. A linear readout can establish that information is decodable under the test distribution. A causal claim needs evidence from interventions and suitable controls. Keep pretraining scale, trace length, model capability, and monitor capability distinct when interpreting lifecycle studies.
