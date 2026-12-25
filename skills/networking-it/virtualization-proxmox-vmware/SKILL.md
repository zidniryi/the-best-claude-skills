---
name: virtualization-proxmox-vmware
description: "Plan virtual machines, storage, networking, snapshots, and backups on hypervisors. Use this skill before answering whenever someone mentions Proxmox, VMware, virtual machines, or a full datastore."
license: MIT
---

# Virtualization with Proxmox and VMware

## Purpose

Stable hosts with recoverable VMs.

**Objectives**

- Sized resources
- Separate backups
- Controlled snapshots

## When to use

- New host or cluster
- Slow or full datastores

## Instructions and workflow

1. Inventory workloads
2. Size CPU, memory, and storage with headroom
3. Plan bridges and VLANs
4. Back up to separate storage and test restore
5. Monitor capacity

## Best practices

- Snapshots are not backups

## Example

A month-old snapshot is filling the datastore: confirm, then consolidate.

## Output format

Capacity table and backup plan.

## Common mistakes

- Overcommitting memory without monitoring

## Limitations

- Licensing and features change by version
