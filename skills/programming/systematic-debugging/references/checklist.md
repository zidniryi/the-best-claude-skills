# Systematic Debugging checklist

## Before changing code
- Exact error text, expected vs actual, environment, and version
- A reproduction, or logs that capture the failure
- What changed: commits, dependencies, configuration, data, traffic

## While investigating
- One hypothesis and one variable at a time
- Trace the bad value to where it was created
- Compare a working case with a failing one

## Before closing
- Test failed before the fix and passes after
- Same pattern searched elsewhere
- Temporary logging removed
