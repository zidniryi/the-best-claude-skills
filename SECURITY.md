# Security Policy

Skills are instructions that an AI assistant follows, and may include scripts it runs. Treat them like code: **read a skill before you install it.**

## Report a vulnerability

Use **Security → Report a vulnerability** (GitHub private vulnerability reporting) on this repository. Please do not open a public issue.

In scope:

- Instructions that could cause data loss, data exfiltration, or unintended external actions
- Prompt injection hidden in skill content or examples
- Vulnerabilities in `scripts/` or CI workflows

## Review rules for contributions

- No remote code execution such as piping a download into a shell
- No instructions to disable permission prompts or safety checks
- Destructive or external actions require explicit user approval in the workflow
