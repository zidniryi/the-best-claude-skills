---
name: aws-architecture
description: "Design AWS workloads with networking, compute, data, identity, and cost trade-offs. Use this skill before answering whenever someone asks how to host or design something on AWS."
license: MIT
---

# AWS Architecture

## Purpose

Fit-for-need AWS design.

**Objectives**

- Least privilege roles
- Multi-zone where needed
- Cost awareness

## When to use

- New AWS workloads
- Architecture review

## Instructions and workflow

1. Capture load, availability, and data needs
2. Choose managed services first
3. Design VPC and IAM
4. Plan backup and monitoring
5. Estimate cost with stated assumptions

## Best practices

- Use separate accounts per environment

## Example

Static site on object storage plus CDN instead of servers.

## Output format

Diagram, service choices, cost estimate.

## Common mistakes

- Public databases
- Long-lived access keys where an IAM role would work

## Limitations

- Verify quotas and prices in current docs
