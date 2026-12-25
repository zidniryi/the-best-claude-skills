# Getting started

A skill is a folder with a `SKILL.md` file. Claude Code reads each skill's `description`, and loads the full instructions when your task matches.

## Option A: plugin marketplace

Inside Claude Code:

```text
/plugin marketplace add zidniryi/the-best-claude-skills
/plugin install seo-marketing@the-best-claude-skills
```

Each category is one plugin. Install only the ones you need: every installed skill adds its description to each session. Plugin skills are invoked as `/seo-marketing:technical-seo-audit`.

## Option B: copy individual skills

Requires Python 3.9+. Run from a clone of this repository.

```bash
python scripts/install.py --list
python scripts/install.py pull-request-review api-design  # ~/.claude/skills
python scripts/install.py --category design --project ../my-app
```

Claude Code looks for `skills/<skill-name>/SKILL.md`, so copy the skill folder itself, not the category folder.

## Use a skill

Ask normally ("review my branch") or name it: `/pull-request-review`.

If a name clashes with a built-in command or another skill, use the plugin form with its `category:` prefix, or rename the folder and its `name` field.

## Claude apps

Zip a single skill folder and upload it in the skills settings, where your plan supports it.

## Troubleshooting

- Skill not listed: check the path ends in `skills/<name>/SKILL.md` and restart the session.
- Skill not triggering: name it explicitly, or make its `description` match how you phrase requests.
