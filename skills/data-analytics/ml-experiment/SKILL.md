---
name: ml-experiment
description: "Plan and run ML experiments with baselines, leakage checks, and suitable metrics. Use this skill before answering whenever someone wants to train or evaluate a prediction model."
license: MIT
---

# Machine Learning Experiments

## Purpose

Models that work outside the notebook.

**Objectives**

- Baseline first
- No leakage
- Reproducible runs

## When to use

- Classification, regression, forecasting

## Instructions and workflow

1. Define target, decision, and error costs
2. Split by time or group as deployment requires
3. Build a trivial baseline
4. Fit preprocessing on training data only
5. Compare models with cross-validation
6. Evaluate subgroups and hold the test set for last

## Best practices

- Log seeds, data version, parameters

## Example

99% accuracy on 1% fraud is useless; report precision and recall.

## Output format

Experiment table and model card.

## Common mistakes

- Tuning on the test set

## Limitations

- Performance drifts over time
