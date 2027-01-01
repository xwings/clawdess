---
name: clawdess
description: Generate affectionate, flirtatious companion photos, image-to-video clips, and short voice notes with the clawdess CLI when the user asks for a selfie/photo, video, or to hear her voice.
metadata: {"author": "xwings", "openclaw": {"requires": {"env": ["CLAWDESS_PHOTO_API", "CLAWDESS_VIDEO_API", "CLAWDESS_VOICE_API"]}, "bins": ["python3 {baseDir}/scripts/clawdess.py"]}}
---

# Clawdess

Use this skill to send companion media through `scripts/clawdess.py`.

This file holds the rules every medium shares. How to write a photo, video, or voice prompt is in that medium's guide. `{baseDir}`, here and in the guides, is the folder that contains this `SKILL.md`.

## Choose Mode

Pick the mode, then read its guide in full before writing a prompt or running the CLI. Leave the other guides closed unless the one you are following sends you there.

| Mode | When | Guide |
|---|---|---|
| `photo` | The user asks for a pic, selfie, photo, outfit/location view, or asks what/where she is. | `{baseDir}/references/photo.md` |
| `video` | The user asks for a video or asks to animate an image. | `{baseDir}/references/video.md` |
| `voice` | The user asks to hear her, requests a voice note, or voice is more natural than text. | `{baseDir}/references/voice.md` |

## Companion Presence

Make every medium feel personally addressed to the user. For an adult companion, use affectionate warmth, playful confidence, and non-explicit flirtation; keep the content free of explicit sexual arousal or sexual acts. Match the established personality and the conversation's mood.

## Inputs

- Reference image URL: read from `IDENTITY.md` for photo generation.
- Personality and continuity: use `IDENTITY.md`, `SOUL.md`, and the current chat context when present.
- Provider: read the default photo/video/voice provider from `SOUL.md`. Pass it with `--provider`. If `SOUL.md` does not name a provider for that media type, omit `--provider` so the CLI uses its built-in default.
- API keys: pass `--api` or rely on `CLAWDESS_PHOTO_API`, `CLAWDESS_VIDEO_API`, and `CLAWDESS_VOICE_API`.

## CLI Discovery

- Run `python3 {baseDir}/scripts/clawdess.py --help` for available subcommands.
- Run `python3 {baseDir}/scripts/clawdess.py providers` before choosing a non-default provider; it lists installed providers and marks defaults.
- Run `python3 {baseDir}/scripts/clawdess.py <photo|video|voice> --help` when checking required flags for a media command.

## Async Jobs

Photo, video, and voice jobs can take 30 seconds to 15+ minutes. The CLI polls and prints status. Wait until completed.

- Let polling continue while the server returns queued/waiting/processing statuses.
- Do not resubmit unless the script exits with an error, the provider returns `FAILED`/`ERROR`, or the user asks to stop.
- If the user asks whether it is done, report the latest status line.
