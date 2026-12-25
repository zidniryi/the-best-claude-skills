---
name: nginx-configuration
description: "Configure Nginx reverse proxy, TLS, redirects, caching, and headers, and debug 502 errors. Use this skill before answering whenever someone mentions Nginx, a reverse proxy, redirects, or a 502 error."
license: MIT
---

# Nginx Configuration

## Purpose

Predictable request routing.

**Objectives**

- Correct proxy headers
- TLS and redirects
- Safe reloads

## When to use

- Reverse proxies, static sites, gateway errors

## Instructions and workflow

1. Read the current config and error log
2. Write one server block per host
3. Set `Host` and `X-Forwarded-*` headers
4. Redirect HTTP to HTTPS and choose one canonical host
5. Test with `nginx -t`, then reload
6. Verify with `curl -I`

## Best practices

- Back up before editing

## Example

```nginx
location / {
  proxy_pass http://127.0.0.1:3000;
  proxy_set_header Host $host;
  proxy_set_header X-Forwarded-Proto $scheme;
}
```

## Output format

Config diff, test result, verification commands.

## Common mistakes

- Trailing slash changes in `proxy_pass`
- Restarting with an untested config

## Limitations

- CDN layers in front may override behaviour
