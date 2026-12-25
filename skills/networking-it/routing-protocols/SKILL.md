---
name: routing-protocols
description: "Plan and troubleshoot OSPF and BGP neighbors, advertisements, and route selection. Use this skill before answering whenever someone mentions OSPF or BGP, or routes between sites not working."
license: MIT
---

# OSPF and BGP Routing

## Purpose

Predictable paths with no leaks.

**Objectives**

- Stable adjacencies
- Filtered advertisements
- Tested failover

## When to use

- Neighbors stuck or flapping
- Adding sites or providers

## Instructions and workflow

1. Draw the topology with addresses and areas or AS numbers
2. Check neighbor state and matching parameters
3. Inspect received and advertised routes
4. Apply inbound and outbound filters
5. Test failover in a window

## Best practices

- Always filter BGP advertisements

## Example

OSPF stuck in EXSTART often points to an MTU mismatch.

## Output format

Topology, findings, configuration changes, verification.

## Common mistakes

- Redistributing without filters

## Limitations

- Provider policies affect internet routing
