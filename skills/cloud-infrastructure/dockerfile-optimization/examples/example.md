# Docker Images: worked example

An illustrative example with invented details.

**Request:** "Every code change reinstalls all packages."

**Cause:** `COPY . .` comes before `RUN npm ci`, so any change invalidates the install layer.

```dockerfile
COPY package*.json ./
RUN npm ci
COPY . .
```
**Verify:** change one source file and confirm the install step is cached.
