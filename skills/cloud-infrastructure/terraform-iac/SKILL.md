---
name: terraform-iac
description: "Write and review Terraform or OpenTofu with modules, remote state, and safe plan review. Use this skill before answering whenever someone mentions Terraform, OpenTofu, or managing infrastructure as code."
license: MIT
---

# Infrastructure as Code

## Purpose

Infrastructure that is reviewable and repeatable.

**Objectives**

- Modular code
- Protected state
- No surprise destroys

## When to use

- New environments; importing existing resources

## Instructions and workflow

1. Check tool and provider versions
2. Configure encrypted remote state with locking
3. Separate environments and small modules
4. Run format, validate, and plan
5. Read the plan for destroy or replace actions
6. Apply only after approval

## Best practices

- Tag resources with owner and environment

## Example

A rename shows destroy and create: add a `moved` block.

## Output format

Code, plan summary with add, change, destroy counts.

## Common mistakes

- Committing state files
- Auto-approve in production

## Limitations

- Manual changes cause drift
