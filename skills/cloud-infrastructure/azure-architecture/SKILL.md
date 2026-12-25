---
name: azure-architecture
description: "Design Azure solutions with resource groups, identity, networking, and managed services. Use this skill before answering whenever someone asks how to host or design something on Azure."
license: MIT
---

# Azure Architecture

## Purpose

Organized and secure Azure estate.

**Objectives**

- Managed identities
- Naming and tagging
- Right service tier

## When to use

- New Azure projects
- Migration planning

## Instructions and workflow

1. Capture requirements
2. Plan subscriptions and resource groups
3. Prefer managed identity over secrets
4. Choose compute and data services
5. Set monitoring and budgets

## Best practices

- Define it as code
- Put budgets and tags in place before the first deployment

## Example

App Service reads Key Vault through managed identity.

## Output format

Diagram, resource list, cost notes.

## Common mistakes

- One resource group for everything

## Limitations

- Service features vary by region
