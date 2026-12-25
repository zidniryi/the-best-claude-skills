# Contributing

New skills, fixes, and better examples are all welcome.

## Before you start

- Search the [category index](docs/category-index.md) to avoid duplicates. Improving a skill beats adding a near-copy.
- Read [Skill development](docs/skill-development.md).

## Add a skill

1. Fork and create a branch.
2. Copy [the template](docs/skill-template.md) to `skills/<category>/<skill-name>/SKILL.md`.
3. Fill every section with advice you have used on real work.
4. Regenerate indexes and validate:

```bash
python scripts/build_index.py
python scripts/validate.py
```

5. Try the skill in Claude Code on a realistic task and say what happened in your pull request.

## Quality bar

A skill is accepted when it:

- changes what the assistant does, not only restates general knowledge
- has a description that says what it does and when to use it
- has concrete steps, a real example, and a defined output
- states its limitations honestly
- contains no secrets, personal data, invented statistics, or made-up links
- is your own work or compatibly licensed, with attribution

## Not accepted

- Placeholder or bulk-generated filler skills
- Offensive security without an authorization boundary
- Instructions that hide actions from users, weaken safety controls, or send data to third parties without clear disclosure
- Promotional or affiliate content

## Linking external projects

The curated list in the README accepts projects that are public, maintained, and clear about their licence. Explain in the pull request why it helps readers. Do not quote star counts from memory.
