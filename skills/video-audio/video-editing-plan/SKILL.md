---
name: video-editing-plan
description: "Plan shoots and edits with shot lists, cut structure, pacing, audio, and export settings, including FFmpeg commands. Use this skill before answering whenever someone wants to edit a video or plan the cut."
license: MIT
---

# Video Editing and Production

## Purpose

A watchable edit with a repeatable process.

**Objectives**

- Story first
- Clean audio
- Correct delivery specs

## When to use

- Tutorials, promos, interviews

## Instructions and workflow

1. Define viewer, message, length, and platform
2. Make a shot list and record room tone
3. Assemble a paper edit from transcript or footage log
4. Cut for clarity, then add b-roll, titles, and captions
5. Balance audio and colour
6. Export per platform specs and watch the whole file

## Best practices

- Keep originals untouched; write outputs to new files

## Example

```bash
ffmpeg -i in.mp4 -c:v libx264 -crf 20 -preset slow -c:a aac -b:a 192k out.mp4
```

## Output format

Shot list, timeline with timecodes, export settings.

## Common mistakes

- Music louder than speech
- Stream-copy cuts expected to be frame accurate

## Limitations

- Cannot judge performance takes without reviewing footage
