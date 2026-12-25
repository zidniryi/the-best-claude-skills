# Secure Coding Review: worked example

An illustrative example with invented details.

**Request:** "Is this download route safe?" (`GET /reports/:id` checks login only.)

| Severity | Location | Weakness | Attack path | Fix |
|---|---|---|---|---|
| High | `routes/reports.js:12` | No ownership check | A logged-in user changes `:id` and downloads another account's report | Query by ID and account; return 404 otherwise |

**Test:** user B requests user A's report and receives 404.
**Not checked:** login middleware and dependencies were not provided.
