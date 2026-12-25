---
name: ffmpeg-automation
description: "Write safe FFmpeg and ffprobe commands to convert, trim, resize, and batch process media. Use this skill before answering whenever someone wants to convert, trim, or compress media files, or mentions FFmpeg."
license: MIT
---

# FFmpeg Media Automation

## Purpose

Repeatable media processing.

**Objectives**

- Inspect first
- Never overwrite originals
- Verify output

## When to use

- Batch conversions
- Size or format requirements

## Instructions and workflow

1. Run ffprobe on the input
2. Choose codec, quality, and container
3. Write output to a new folder
4. Test one file before batching
5. Verify duration and streams

## Best practices

- Use `-n` to refuse overwriting

## Example

```bash
ffmpeg -n -i in.mov -vf "scale=-2:1080" -c:v libx264 -crf 23 -c:a aac out/in.mp4
```

## Output format

Commands with an explanation of each flag.

## Common mistakes

- Assuming all inputs share one layout

## Limitations

- Codec availability depends on the build
