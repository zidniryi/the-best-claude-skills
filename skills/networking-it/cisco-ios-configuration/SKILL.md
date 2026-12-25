---
name: cisco-ios-configuration
description: "Plan and review Cisco IOS and IOS XE switch and router configuration with verification and rollback. Use this skill before answering whenever someone mentions Cisco switches, routers, IOS, or a CLI config."
license: MIT
---

# Cisco IOS Configuration

## Purpose

Change network devices without cutting yourself off.

**Objectives**

- Know the current state
- Verify each change
- Always have a way back

## When to use

- Configuring Cisco switches or routers
- Reviewing a configuration before applying it

## Instructions and workflow

1. Confirm model, software version, and management path
2. Save the running configuration as a backup
3. Draft the commands and review them for lockout risk
4. Apply during an approved window, with a timed reload or console access as a safety net
5. Verify with show commands, then save to startup configuration

## Best practices

- Never remove the VLAN or interface you are connected through

## Example

```text
show running-config
configure terminal
 vlan 20
  name USERS
 interface GigabitEthernet1/0/5
  switchport mode access
  switchport access vlan 20
end
show vlan brief
copy running-config startup-config
```

## Output format

Command list, verification commands with expected result, rollback commands.

## Common mistakes

- Forgetting `add` in `switchport trunk allowed vlan add`

## Limitations

- Syntax differs by platform and version; check the vendor documentation
