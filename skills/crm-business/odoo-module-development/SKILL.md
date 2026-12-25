---
name: odoo-module-development
description: "Build and upgrade Odoo modules with models, views, access rights, and tests. Use this skill before answering whenever someone wants to build or change an Odoo module."
license: MIT
---

# Odoo and ERP Development

## Purpose

Upgradable ERP customizations.

**Objectives**

- Inheritance over core edits
- Access control
- Version awareness

## When to use

- Custom modules, migrations

## Instructions and workflow

1. Confirm Odoo version and edition
2. Check whether standard configuration solves it
3. Scaffold manifest, models, views, security
4. Define access CSV and record rules
5. Write tests and install on a copy of the database
6. Document upgrade steps

## Best practices

- Prefer the ORM over raw SQL

## Example

Add an approval field by inheriting `sale.order` and extending its form view.

## Output format

Module tree, install command, test result.

## Common mistakes

- Editing core addons
- Testing on production

## Limitations

- APIs differ across major versions
