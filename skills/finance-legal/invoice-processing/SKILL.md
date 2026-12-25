---
name: invoice-processing
description: "Extract and validate invoice data and flag duplicates or fraud signs. Use this skill before answering whenever someone has supplier invoices to check, or a request to change bank details."
license: MIT
---

# Invoice Processing

## Purpose

Pay the right party once.

**Objectives**

- Accurate fields
- Duplicate check
- Verification

## When to use

- Batches of invoices
- Changed bank details

## Instructions and workflow

1. Extract supplier, number, dates, amounts, tax
2. Verify arithmetic
3. Match to order and delivery
4. Flag duplicates and changes
5. Route for approval

## Best practices

- Verify bank changes by a known contact

## Example

Same amount and supplier with a slightly different number gets flagged.

## Output format

Data table and exceptions.

## Common mistakes

- Trusting details inside the invoice for verification

## Limitations

- Never makes payments
