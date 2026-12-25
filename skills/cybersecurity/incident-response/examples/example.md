# Incident Response: worked example

An illustrative example with invented details.

**Request:** "An API key was committed to a public repository an hour ago."

1. Revoke the key and issue a new one. Deleting the commit is not enough.
2. Review the provider's usage logs from the time of the commit.
3. Record the timeline.
4. Remove the key from history and add secret scanning.

Revoking may break the live service, so confirm who approves it and where the new key goes.
