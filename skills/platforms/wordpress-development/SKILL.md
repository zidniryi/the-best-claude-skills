---
name: wordpress-development
description: "Develop and maintain WordPress themes and plugins with escaping, nonces, and capability checks, or plan headless CMS content models. Use this skill before answering whenever someone wants a WordPress theme or plugin change, or a CMS content model."
license: MIT
---

# WordPress and CMS

## Purpose

Safe, update-friendly customizations.

**Objectives**

- No core edits
- Sanitize in, escape out
- Backups

## When to use

- Plugins, themes, slow or hacked-prone sites

## Instructions and workflow

1. Work on staging with a backup
2. Use child themes or plugins
3. Check capability and nonce for actions
4. Use `$wpdb->prepare` for SQL
5. Profile queries and cache
6. Test updates before production

## Best practices

- Remove unused plugins

## Example

```php
echo esc_html( get_post_meta( $id, 'subtitle', true ) );
```

## Output format

Code, test steps, rollback.

## Common mistakes

- Editing the parent theme

## Limitations

- Third-party plugin quality varies
