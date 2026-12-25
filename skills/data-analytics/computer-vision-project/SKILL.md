---
name: computer-vision-project
description: "Plan image classification or detection work with data collection, labelling, and evaluation. Use this skill before answering whenever someone wants software to recognize, count, or inspect things in images or video."
license: MIT
---

# Computer Vision Projects

## Purpose

A vision model judged on real conditions.

**Objectives**

- Representative images
- Consistent labels
- Per-class metrics

## When to use

- Defect detection, object counting, document images
- A model that works in the lab but not on site

## Instructions and workflow

1. Define the decision and cost of each error
2. Try a pretrained or hosted model as the baseline
3. Collect images across lighting, angles, and devices with consent
4. Write labelling rules and check agreement
5. Split by source to avoid leakage and review failures visually

## Best practices

- Get the camera setup right before tuning models

## Example

Roof-damage detection is tested on photos from houses absent from training.

## Output format

Data plan, labelling guide, and metric table by class.

## Common mistakes

- Near-identical frames in both train and test

## Limitations

- Performance can drop sharply in new environments
