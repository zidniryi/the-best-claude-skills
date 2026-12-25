# Systematic Debugging: worked example

An illustrative example with invented details.

**Request:** "Users sometimes get logged out after a few minutes."

**Symptom:** random 401 responses, only in production with two app instances.
**Reproduction:** run two instances locally behind a proxy; alternate requests return 401.
**Root cause:** each instance generates its own session secret at startup, so a cookie signed by one is rejected by the other.
**Fix:** load one secret from configuration and fail at startup when it is missing.
**Regression test:** sign a session with app A, verify it with app B.
**Other places at risk:** CSRF token signing uses the same pattern.
