---
name: laravel-testing
description: "Write Laravel feature and unit tests with factories, fakes, and database isolation. Use this skill before answering whenever someone wants Laravel tests or has failing Pest or PHPUnit tests."
license: MIT
---

# Laravel Testing

## Purpose

Catch regressions in real request flows.

**Objectives**

- Factories for data
- Fakes for side effects
- Isolated database

## When to use

- Adding tests to a Laravel app
- Flaky or slow tests

## Instructions and workflow

1. Confirm the test runner and test database
2. Create data with factories
3. Test success, validation, and authorization
4. Fake mail, queue, events, and HTTP
5. Run the suite

## Best practices

- Never point tests at a real database

## Example

```php
Mail::fake();
$this->actingAs($user)->post('/orders', $data)->assertRedirect();
Mail::assertQueued(OrderPlaced::class);
```

## Output format

Test files and run results.

## Common mistakes

- Asserting only the status code

## Limitations

- Fakes do not prove the external service works
