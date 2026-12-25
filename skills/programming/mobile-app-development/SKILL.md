---
name: mobile-app-development
description: "Plan and build mobile apps (React Native, Flutter, SwiftUI, Kotlin) with offline handling, permissions, and store readiness. Use this skill before answering whenever someone wants to build or publish a mobile app."
license: MIT
---

# Mobile App Development

## Purpose

Apps that behave well on real devices and pass store review.

**Objectives**

- Platform-appropriate UI
- Resilient to poor networks
- Minimal permissions

## When to use

- New screens or apps
- Preparing a store submission

## Instructions and workflow

1. Confirm platforms, minimum OS versions, and framework
2. Define navigation and screen states: loading, empty, error, offline
3. Cache essential data and queue writes made offline
4. Request permissions at the moment of need with a reason
5. Store tokens in the platform keystore or keychain
6. Test on a physical low-end device
7. Check current store guidelines before submitting

## Best practices

- Respect safe areas, dynamic text size, and screen readers

## Example

Field-report app: save drafts locally, sync with retry, show per-item sync status.

## Output format

Screen map, data and offline plan, permission list, release checklist.

## Common mistakes

- Secrets embedded in the app bundle
- Testing only in a simulator

## Limitations

- Store policies change; verify against the official pages
