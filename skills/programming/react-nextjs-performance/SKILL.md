---
name: react-nextjs-performance
description: "Diagnose and fix slow React or Next.js pages (rendering, data fetching, bundle size, Core Web Vitals). Use this skill before answering whenever someone says a React or Next.js app is slow or laggy."
license: MIT
---

# React and Next.js Performance

## Purpose

Fix the measured bottleneck, not the imagined one.

**Objectives**

- Improve LCP, INP, and CLS
- Cut unnecessary client JavaScript and re-renders
- Remove request waterfalls

## When to use

- Poor field metrics or Lighthouse scores
- Slow interactions, long hydration, large bundles

## Instructions and workflow

1. Measure first: field data if available, then a throttled lab run and the React Profiler
2. Classify the bottleneck: network waterfall, server time, bundle, hydration, or re-render
3. Waterfalls: fetch in parallel, move fetching to the server, stream with Suspense
4. Bundle: analyze it, lazy-load below-the-fold and heavy widgets, keep client boundaries at the leaves
5. Images and fonts: size them, prioritize the LCP image, use font optimization
6. Re-renders: move state down, stabilize props, memoize only what the profiler shows is costly
7. Re-measure with the same method and report before and after

## Best practices

- Check the framework version before advising; caching defaults differ between Next.js releases
- Prefer Server Components for non-interactive content

## Example

LCP 4.8s: hero image is lazy-loaded and data is fetched in `useEffect`. Fetch on the server, mark the image as priority, re-run the same throttled test.

## Output format

| Metric | Before | After | Change made |
|---|---|---|---|

## Common mistakes

- Wrapping everything in `useMemo`
- Putting `"use client"` at the root layout
- Comparing a dev build with a production build

## Limitations

- Lab numbers do not replace real-user monitoring
