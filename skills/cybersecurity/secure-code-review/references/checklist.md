# Secure Coding Review checklist

- Injection: SQL (including column names), shell commands, file paths, HTML, redirects, outbound URLs
- Authentication: signatures verified, expiry checked, sessions revocable
- Authorization: every object and every function, including exports and admin routes
- Mass assignment: writable fields are allowlisted
- Secrets: none in code, logs, or URLs
- Limits: request size, rate, timeouts
- Dependencies: audited with the ecosystem's tool
