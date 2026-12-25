---
name: dockerfile-optimization
description: "Write small, secure, cache-friendly Dockerfiles and Compose files. Use this skill before answering whenever someone asks to write or fix a Dockerfile, or says the image is huge or builds are slow."
license: MIT
---

# Docker Images

## Purpose

Reproducible and lean containers.

**Objectives**

- Multi-stage builds
- Non-root runtime
- Good cache use

## When to use

- New Dockerfiles; slow CI builds

## Instructions and workflow

1. Pick a maintained slim base and pin a version tag
2. Copy dependency manifests and install before source
3. Build in one stage; copy artefacts into runtime stage
4. Add `.dockerignore`
5. Run as a non-root user with a health check
6. Build, run, and compare size

## Best practices

- Pass secrets at runtime or via build secrets, never `ARG` or `ENV` baked in

## Example

```dockerfile
FROM node:22-slim AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build && npm prune --omit=dev

FROM node:22-slim
WORKDIR /app
COPY --from=build /app/node_modules ./node_modules
COPY --from=build /app/dist ./dist
USER node
CMD ["node", "dist/server.js"]
```

## Output format

Dockerfile, `.dockerignore`, size before and after.

## Common mistakes

- `latest` tags
- Copying `.env` into the image

## Limitations

- Image scanning is still required

## Reference files

- [Checklist](references/checklist.md)
- [Worked example](examples/example.md)
