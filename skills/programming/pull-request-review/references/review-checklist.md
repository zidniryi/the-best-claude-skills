# Code review checklist

## Correctness
- Empty, null, zero, negative, and very large inputs
- Off-by-one and boundary comparisons
- Every caller of a changed signature or return shape

## Security
- Untrusted input reaching queries, commands, paths, HTML, or outbound requests
- Authorization checked per object, not only authentication
- Secrets in code or logs

## Data
- Migration reversible and safe on existing rows
- Transactions around multi-step writes

## Concurrency
- Double submit, retries, and check-then-act races

## Errors
- Failures surfaced, not swallowed
- Timeouts on network calls

## Tests
- A test fails without the change
