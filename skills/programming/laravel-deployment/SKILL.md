---
name: laravel-deployment
description: "Deploy Laravel safely with environment config, caching, migrations, queues, and rollback. Use this skill before answering whenever someone is deploying Laravel or it breaks after release."
license: MIT
---

# Laravel Deployment

## Purpose

Releases without downtime surprises.

**Objectives**

- Correct environment
- Cached config
- Restarted workers

## When to use

- First deployment
- Errors after release

## Instructions and workflow

1. Back up the database
2. Install dependencies without development packages
3. Set production environment with debug off
4. Run migrations after review, then cache config and routes
5. Restart queue workers and check the scheduler

## Best practices

- Keep a previous release to switch back to

## Example

```bash
composer install --no-dev --optimize-autoloader
php artisan migrate --force
php artisan optimize
php artisan queue:restart
```

## Output format

Deploy script and rollback steps.

## Common mistakes

- Leaving APP_DEBUG true

## Limitations

- Hosting platforms differ
