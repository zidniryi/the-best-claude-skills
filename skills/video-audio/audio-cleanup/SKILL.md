---
name: audio-cleanup
description: "Clean and master spoken audio with noise reduction, EQ, compression, and loudness targets. Use this skill before answering whenever someone has noisy, quiet, or uneven audio."
license: MIT
---

# Audio Editing and Cleanup

## Purpose

Intelligible, consistent audio.

**Objectives**

- Reduce noise without artefacts
- Even levels
- Platform loudness

## When to use

- Podcasts, voiceovers, meeting recordings

## Instructions and workflow

1. Keep the original; inspect levels and problems
2. Apply high-pass, then noise reduction conservatively
3. EQ, de-ess, compress
4. Normalize loudness (about -16 LUFS for podcasts, -14 for many video platforms)
5. Listen on headphones and a phone speaker

## Best practices

- Process in small steps and compare

## Example

```bash
ffmpeg -i raw.wav -af "highpass=f=80,afftdn,loudnorm=I=-16:TP=-1.5:LRA=11" clean.wav
```

## Output format

Processing chain, commands, measured loudness.

## Common mistakes

- Over-aggressive denoise giving a watery sound

## Limitations

- Clipping and heavy echo cannot be fully repaired
