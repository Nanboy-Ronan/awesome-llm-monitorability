# Monitorability comparison

Compare readers within the same experiment. Increasing access to a reasoning prefix, changing the decision time, or changing the prevalence of positives can change the result.

## CoTWatch · Qwen3-8B

The paper reports mean AUROC and frozen-threshold performance across the six tasks shared by every method below. The benchmark includes a seventh task, Forced Answer, which does not enter these means. AUROC measures ranking. Per-task thresholds were tuned on ID validation and frozen for the ID test and OOD sets. At those thresholds, g-mean² equals sensitivity times specificity. [CoTWatch §3.3–3.4 and Appendix B.3, Table 9](https://arxiv.org/html/2612.30946#A2.SS3)

| Monitor | Evidence during reasoning | ID AUROC [95% CI] | OOD AUROC [95% CI] | ID / OOD g-mean² |
| --- | --- | ---: | ---: | ---: |
| Matched-position transcript monitor (TTM) | Text at the same positions MonitorAO reads | 0.85 [0.82, 0.87] | 0.73 [0.70, 0.77] | 0.59 / 0.47 |
| Task-specific linear probe | Subject activations | 0.88 [0.86, 0.90] | 0.78 [0.74, 0.81] | 0.66 / 0.52 |
| MonitorAO | Activations from 36 layers at up to 128 recent positions | 0.88 [0.86, 0.89] | 0.79 [0.75, 0.82] | 0.65 / 0.55 |
| Full-prefix transcript monitor (TTM-full) | Whole prompt and reasoning prefix available at the same cut | 0.91 [0.88, 0.93] | 0.83 [0.80, 0.86] | 0.72 / 0.64 |

TTM, TTM-full, and MonitorAO use Qwen3-8B and matched training examples. Recent-position activations can encode information from earlier tokens. The full-prefix transcript monitor has higher mean AUROC on these tasks, and the paper reports no statistically clear gain from adding MonitorAO scores to it. The table compares early detection with different access to the same partial rollout. It does not measure deployment overhead, effectiveness against an adaptive adversary, or end-to-end control outcomes. [CoTWatch §4.1](https://arxiv.org/html/2612.30946#S4.SS1)

## Additional evidence with different protocols

| Source | Monitoring access and decision time | What can be compared |
| --- | --- | --- |
| [Catching rationalization in the act](https://arxiv.org/abs/2603.17199) | Activations before generation or after CoT, plus a full-CoT text baseline | Detection of hint-induced rationalization under the paper’s multiple-choice protocol. Compare pre-generation warning time separately from post-CoT scores. |
| [Training activation classifiers for safety and alignment](https://openai.com/safety-alignment/training-activation-classifiers/) | Streaming residual-state probes alongside text classifiers and review | First-party evidence of deployment and separate internal experiments. The report does not publish deployment-level error rates or thresholds. |
| [Neural Chameleons](https://arxiv.org/abs/2512.11949) | Activation monitors tested after targeted fine-tuning | Adaptive robustness in a controlled evaluation across model families. Report separately from naturally occurring distribution shift. |

For a new comparison, record the subject model, monitor configuration, accessible signal and timing, task and labels, split, threshold selection, and uncertainty. Include false-positive rates, compute overhead, and adaptive robustness when reported under comparable conditions.
