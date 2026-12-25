---
name: 3d-scene-planning
description: "Plan 3D models, scenes, and renders (Blender, Three.js) with references, topology, lighting, and performance budgets. Use this skill before answering whenever someone mentions Blender, Three.js, a 3D model, or a product render."
license: MIT
---

# 3D Design and Scene Planning

## Purpose

Avoid expensive rework by planning before modelling.

**Objectives**

- Defined use and budget
- Correct scale
- Intentional lighting

## When to use

- Product visualisation, web 3D, explainer scenes

## Instructions and workflow

1. Define output: still, animation, or real-time, with resolution and deadline
2. Collect references and real dimensions
3. Block out with primitives and lock camera
4. Model, UV, and apply PBR materials
5. Light with key, fill, rim or an environment map
6. Set polygon and texture budgets for real-time; export glTF

## Best practices

- Render low-resolution tests first

## Example

Web product viewer: under 100k triangles, 2K textures, compressed glTF, static fallback image.

## Output format

Shot list, asset list, budgets, render settings.

## Common mistakes

- Detailing parts the camera never sees

## Limitations

- Visual quality requires human art direction
