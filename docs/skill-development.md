# Skill development

## Layout

```
skills/<category>/<skill-name>/
├── SKILL.md       required
├── references/    detail loaded only when needed
├── examples/      sample outputs
└── scripts/       deterministic helpers
```

## Frontmatter

| Field | Rule |
|---|---|
| `name` | Required here. 1-64 chars of `a-z`, `0-9`, single hyphens. Same as the folder name. Unique across categories. |
| `description` | Required. Up to 1024 chars. Say what it does, then "Use when ...". |
| `license` | Optional. |
| `compatibility`, `metadata`, `allowed-tools` | Optional, per the [Agent Skills specification](https://agentskills.io/specification). |

Quote any value containing `: `.

Descriptions that name the words users type, and say "Use this skill before answering whenever ...", loaded far more often in [our tests](evaluation.md).

## Writing tips

- The description decides whether the skill loads. Use the words users use.
- Keep `SKILL.md` under 500 lines; move detail to `references/`, one level deep.
- Explain why a rule exists. Reasons generalize better than commands.
- Do not repeat what the model already knows; add the judgement, order, and checks.
- Prefer a script for anything that must be exact.
- Require approval before destructive or external actions.

## Test a skill

1. Write 3 realistic requests, including one that should *not* trigger it.
2. Run each with and without the skill.
3. Keep only instructions that improve results.

## References

- [Agent Skills specification](https://agentskills.io/specification)
- [Claude Code skills documentation](https://code.claude.com/docs/en/skills)
- [Plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces)
