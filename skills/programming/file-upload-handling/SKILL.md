---
name: file-upload-handling
description: "Accept user files safely with type and size checks, safe storage, and access control. Use this skill before answering whenever someone is adding file or image uploads."
license: MIT
---

# Secure File Uploads

## Purpose

Uploads cannot harm the server or other users.

**Objectives**

- Validate content
- Store outside the web root
- Authorize downloads

## When to use

- Avatars, documents, imports
- Security review of uploads

## Instructions and workflow

1. Set allowed types and size limits on the server
2. Check file content, not just the extension
3. Generate new file names
4. Store privately, preferably in object storage
5. Serve with safe headers after an ownership check
6. Scan or process in isolation when risk is high

## Best practices

- Re-encode images to strip hidden content and metadata

## Example

An uploaded SVG is served as a download so scripts cannot run on your origin.

## Output format

Validation rules, storage layout, code, abuse tests.

## Common mistakes

- Trusting the client's content type

## Limitations

- Scanning cannot catch every malicious file
