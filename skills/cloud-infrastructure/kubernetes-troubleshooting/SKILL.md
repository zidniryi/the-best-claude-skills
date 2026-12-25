---
name: kubernetes-troubleshooting
description: "Diagnose pods that crash, stay pending, or cannot be reached, using read-only kubectl first. Use this skill before answering whenever someone says a pod crashes, stays pending, or a Kubernetes service is unreachable."
license: MIT
---

# Kubernetes Troubleshooting

## Purpose

Find the failing layer without making it worse.

**Objectives**

- Read-only investigation
- Root cause
- Safe fix

## When to use

- Failing deployments or services

## Instructions and workflow

1. Confirm context and namespace
2. `kubectl get pods,events`
3. `kubectl describe pod` and `kubectl logs --previous`
4. Check probes, resources, image, config, secrets references
5. For networking check Service selectors, endpoints, ingress, network policies
6. Propose the change to manifests and get approval before applying

## Best practices

- Fix in source manifests, not by live edit

## Example

Empty endpoints: Service selector `app: api` but pods are labelled `app: api-server`.

## Output format

Symptom, evidence, cause, manifest diff, verification command.

## Common mistakes

- Deleting pods repeatedly
- Working on the wrong cluster

## Limitations

- Node and cloud provider faults need their own logs
