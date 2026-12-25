# Prompt Engineering: worked example

An illustrative example with invented details.

**Before:** "Summarize this ticket."

**After:**
```text
You help a support lead decide which tickets to handle first.
Summarize the ticket between <ticket> tags in at most 3 lines:
1. The customer's problem
2. What they need from us
3. Urgency: low, normal, or high, with the reason
If something is not in the ticket, write "not stated".
```
**Check:** run both on the same ten tickets and compare.
