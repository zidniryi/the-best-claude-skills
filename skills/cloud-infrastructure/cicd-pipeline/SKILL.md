---
name: cicd-pipeline
description: "Design secure, fast CI/CD pipelines with caching, tests, deploy gates, and rollback. Use this skill before answering whenever someone wants automatic testing and deployment, or says the pipeline is failing or slow."
license: MIT
---

# CI/CD Pipelines

## Purpose

Every change built, checked, and shipped the same way.

**Objectives**

- Fast feedback
- Least-privilege credentials
- Reversible releases

## When to use

- New pipelines; slow or flaky ones

## Instructions and workflow

1. Map stages: lint, test, build, scan, deploy
2. Cache dependencies and run independent jobs in parallel
3. Set minimal token permissions; prefer OIDC over long-lived keys
4. Pin third-party actions to commit SHAs
5. Protect production with approval and environment rules
6. Define health check and rollback

## Best practices

- Build once, promote the same artefact

## Example

```yaml
permissions:
  contents: read
```

## Output format

Pipeline file, required secrets by name, rollback steps.

## Common mistakes

- Running untrusted PR code with secrets

## Limitations

- Provider syntax and limits change
