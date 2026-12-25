---
name: network-troubleshooting
description: "Diagnose connectivity, DNS, DHCP, latency, and packet loss layer by layer. Use this skill before answering whenever someone says the internet, a server, or a device will not connect or is slow."
license: MIT
---

# Network Troubleshooting

## Purpose

Find the failing layer with evidence.

**Objectives**

- Scope the fault
- Test one layer at a time
- Change nothing until located

## When to use

- No connectivity or intermittent drops
- Slow applications over the network

## Instructions and workflow

1. Ask who is affected, since when, and what changed
2. Check link, IP address, gateway, then DNS
3. Compare a working and a failing host
4. Trace the path and check interface errors
5. State cause, fix, and verification

## Best practices

- Ping success does not prove the application port is open

## Example

```bash
ip addr; ip route; ping -c 3 192.0.2.1; dig example.com; nc -vz example.com 443
```

## Output format

Observations by layer, likely cause, next test or fix.

## Common mistakes

- Rebooting before recording the state

## Limitations

- Faults at a provider may only be provable with their help
