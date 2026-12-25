# Docker Images checklist

- Pinned base image tag
- Dependencies installed before source is copied
- Multi-stage; no build tools in runtime
- `.dockerignore` excludes `.git`, `.env`, and dependencies
- Non-root user
- No secrets in layers
- Image built and started, size recorded
