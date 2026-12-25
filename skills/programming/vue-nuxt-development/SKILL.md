---
name: vue-nuxt-development
description: "Build and refactor Vue 3 and Nuxt applications with Composition API, SSR-safe data fetching, and typed components. Use this skill before answering whenever someone mentions Vue or Nuxt."
license: MIT
---

# Vue and Nuxt Development

## Purpose

Write idiomatic, SSR-safe Vue.

**Objectives**

- Clear component boundaries with typed props and emits
- No hydration mismatches
- No state leaking between server requests

## When to use

- New Nuxt pages, composables, server routes
- Migrating Options API code; debugging hydration warnings

## Instructions and workflow

1. Check Vue and Nuxt versions and existing conventions
2. Use `<script setup lang="ts">` with `defineProps` and `defineEmits`
3. Extract reusable logic into `useX` composables
4. Fetch with `useFetch` or `useAsyncData` with stable keys; reserve `$fetch` for event handlers and server code
5. Keep shared state in `useState` or Pinia, never module-level refs
6. Guard browser-only APIs with `onMounted` or `<ClientOnly>`
7. Verify with a production build and a hard reload

## Best practices

- Derive with `computed`; avoid watchers that copy state
- Validate server route input

## Example

Hydration mismatch from `new Date().toLocaleString()` in a template: render on the server with a fixed time zone or move into `ClientOnly`.

## Output format

Changed files, the reason for each, and how SSR behaviour was verified.

## Common mistakes

- Destructuring `reactive` objects and losing reactivity
- Accessing `window` during setup

## Limitations

- Nuxt module behaviour varies by version; confirm in the module's docs
