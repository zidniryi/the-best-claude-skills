---
name: woocommerce-store
description: "Extend WooCommerce with hooks, safe checkout changes, and performance fixes. Use this skill before answering whenever someone mentions WooCommerce."
license: MIT
---

# WooCommerce

## Purpose

Upgrade-safe store changes.

**Objectives**

- Hooks over overrides
- Staging tests
- Backups

## When to use

- Custom fields and rules
- Checkout errors

## Instructions and workflow

1. Back up and use staging
2. Check logs
3. Use actions and filters
4. Test payments in sandbox
5. Deploy and monitor

## Best practices

- Keep plugins few, maintained, and tested together before updating

## Example

```php
add_action( 'woocommerce_after_order_notes', 'my_delivery_note_field' );
```

## Output format

Plugin code and test steps.

## Common mistakes

- Editing WooCommerce files

## Limitations

- Block checkout uses different extension points
