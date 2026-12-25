# API Design checklist

- Every operation lists success and error responses
- One error shape across the API
- List endpoints paginate and cap page size
- Writes that may be retried accept an idempotency key
- Authorization checked per object
- Dates use ISO 8601 with offset; money uses minor units or decimal strings
- Changes are additive within a version
