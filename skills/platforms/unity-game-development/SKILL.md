---
name: unity-game-development
description: "Build Unity gameplay with components, data assets, and profiling. Use this skill before answering whenever someone mentions Unity or a C# game script."
license: MIT
---

# Unity Development

## Purpose

Maintainable, smooth gameplay.

**Objectives**

- Small components
- Data-driven tuning
- Profiled

## When to use

- New mechanics
- Frame drops

## Instructions and workflow

1. Check Unity version
2. Separate data into ScriptableObjects
3. Cache component references
4. Pool frequent objects
5. Profile on target device

## Best practices

- Physics in FixedUpdate

## Example

Bullet pooling removes allocation spikes.

## Output format

Scripts and profiler findings.

## Common mistakes

- `Find` calls every frame

## Limitations

- Scene setup needs the editor
