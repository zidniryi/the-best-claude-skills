---
name: vlan-network-design
description: "Design subnets, VLANs, and access rules between segments. Use this skill before answering whenever someone needs subnets or VLANs planned, or wants guests separated from staff."
license: MIT
---

# VLAN and IP Network Design

## Purpose

A network that is organized and contained.

**Objectives**

- Sized subnets
- Separated trust levels
- Documented plan

## When to use

- New office or renovation
- Flat network with guests and devices mixed

## Instructions and workflow

1. List device groups and counts with growth
2. Assign VLANs and non-overlapping subnets
3. Define which segments may talk
4. Plan gateway, DHCP, and DNS
5. Write the migration order

## Best practices

- Deny between segments by default, then allow what is needed

## Example

Guest VLAN reaches the internet only; cameras cannot reach user PCs.

## Output format

| VLAN | Name | Subnet | Gateway | Allowed to |
|---|---|---|---|---|

## Common mistakes

- Subnets that overlap with VPN peers

## Limitations

- Physical cabling and hardware limits need a site check
