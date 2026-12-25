---
name: pull-request-review
description: "Checklist for reviewing code changes and ranking bugs by severity. Use this skill before answering whenever someone asks you to review, check, or look over code, a diff, a pull request, a branch, or their changes, or asks whether something is safe to merge or ship, even if the change looks small."
license: MIT
---

# Pull Request Review

## Purpose

Catch defects that matter before merge, with evidence the author can act on.

**Objectives**

- Find bugs, data loss, and security holes first; style last
- Give each finding a concrete failure scenario and a fix
- Say clearly whether the change is safe to merge

## When to use

- Reviewing a pull request, commit range, or working-tree diff
- Second opinion before shipping a risky change (auth, payments, migrations)
- Not for: whole-repo security audits (use a security skill) or pure formatting (use a linter)

## Instructions and workflow

1. Read the change description and state in one sentence what the change is meant to do
2. Get the full diff, then open the surrounding code of every changed function, not only the changed lines
3. Search for callers of any changed signature, return shape, or config key
4. Walk [the checklist](references/review-checklist.md): correctness, security, data, concurrency, errors, tests
5. For each suspected bug, trace a concrete input to a wrong result; drop it if you cannot
6. Run existing tests and linters if the environment allows; report what you did not run
7. Rank findings: blocker, should-fix, nit

## Best practices

- Cite `file:line` for every finding
- Separate problems the diff introduces from ones that already existed
- Ask a question instead of asserting when intent is unclear
- Keep nits to a handful

## Example

Prompt: "Review my branch before I merge." A filled-in report is in [examples/example-review.md](examples/example-review.md).

## Output format

```markdown
## Verdict: approve | approve with fixes | request changes
### Blockers
- `path:line` - problem. **Fails when:** input/state -> result. **Fix:** ...
### Should fix
- `path:line` - problem and suggested change
### Nits
- `path:line` - small improvement
### Not verified
```

## Common mistakes

- Reviewing only the diff hunks and missing broken callers
- Reporting theoretical issues with no reachable path
- Rewriting the author's design to personal taste

## Limitations

- Cannot prove absence of bugs
- Runtime behaviour that depends on production data or infrastructure needs human verification
