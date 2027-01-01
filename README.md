# Clawdess

clawdess is more than just a girlfriend. It's the perfect digital companion. Experience a playful, genuine connection with daily photos, captivating videos, and late-night voice notes that make you feel truly special.

## Demo
![alt text](img/clawdess-demo.png)

## Features

- **Photo** — AI-edited selfies from a reference image
- **Video** — Cinematic 30-second image-to-video scenes whose dialogue picks up from the chat; longer videos are chained and merged
- **Voice** — Text-to-speech voice messages

All media can be delivered to WhatsApp, Telegram, Discord, Slack, Signal, and MS Teams via [OpenClaw](https://github.com/openclaw/openclaw).

## Installation

Install as an OpenClaw skill:

```bash
git clone https://github.com/xwings/clawdess ~/.openclaw/skills/clawdess
```

### Requirements

- Python 3
- [OpenClaw](https://github.com/openclaw/openclaw) agent
- [ffmpeg](https://ffmpeg.org/) (with ffprobe) for videos with more than one part

### API Keys

Set your API keys as environment variables:

```bash
export CLAWDESS_PHOTO_API="your-photo-api-key"
export CLAWDESS_VIDEO_API="your-video-api-key"
export CLAWDESS_VOICE_API="your-voice-api-key"
```

Each key must belong to the provider you use. The defaults are FAL for photos, RunningHub for videos, and Aliyun for voice.

Alternatively, pass them per-command with `--api`.

## Usage

```bash
# Generate and send a photo
python3 scripts/clawdess.py photo \
  --prompt "Render this image as make a pic of this person at a cafe, smiling" \
  --image "https://example.com/reference.png" \
  --channel discord --target "CHANNEL_ID"

# Generate a 30-second video scene from an image
python3 scripts/clawdess.py video \
  --prompt "Part 1 of 1, 30 seconds, one continuous scene. ..." \
  --image "https://example.com/photo.png"

# Generate a 60-second video: one --prompt per 30-second part
python3 scripts/clawdess.py video \
  --prompt "Part 1 of 2, 30 seconds, one continuous scene. ..." \
  --prompt "Part 2 of 2, 30 seconds, one continuous scene. ..." \
  --image "https://example.com/photo.png"

# Generate and send a voice message
python3 scripts/clawdess.py voice \
  --prompt "Hey! How are you doing today?" \
  --channel discord --target "CHANNEL_ID"
```

The `--channel` and `--target` flags are optional — omit them to generate media without sending.

Each video `--prompt` renders one part: 30 seconds with RHUB, 15 seconds with XAI. For a longer video, pass one `--prompt` per part: every part starts from the previous part's last frame, and ffmpeg merges the parts into one MP4 in `~/.openclaw/media/clawdess/`. Zipped provider results are unpacked automatically.

## Providers

| Type | Provider | Model | Default |
|------|----------|-------|---------|
| Photo | FAL | Bytedance Seedream 4.5 | Yes |
| Photo | HUOSHANYUN | Doubao Seedream 4.5 | |
| Photo | XAI | Grok Imagine Image | |
| Video | RHUB | MiniMax H3 (RunningHub) | Yes |
| Video | FAL | Wan v2.2 | |
| Video | XAI | Grok Imagine Video | |
| Voice | ALIYUN | Qwen3-TTS-Flash | Yes |
| Voice | ELEVENLABS | Eleven Multilingual v2 | |
| Voice | ZAI | GLM-TTS | |

List installed providers:

```bash
python3 scripts/clawdess.py providers
```

Select a provider with `--provider`:

```bash
python3 scripts/clawdess.py photo --provider HUOSHANYUN ...
python3 scripts/clawdess.py video --provider XAI ...
python3 scripts/clawdess.py voice --provider ZAI ...
```

### Adding a Provider

Create a `.py` file in the corresponding `scripts/photo/`, `scripts/video/`, or `scripts/voice/` directory with a `generate()` function. It will be discovered automatically.

## Project Structure

```
SKILL.md               # Agent entry point: shared rules, picks the guide to read
references/
  photo.md             # Photo prompts
  video.md             # 30-second video scripts and prompts
  voice.md             # Voice notes
scripts/
  clawdess.py          # CLI entry point
  common.py            # Shared helpers (API calls, OpenClaw send, polling)
  photo/               # Photo providers
    fal.py
    huoshanyun.py
    xai.py
  video/               # Video providers
    fal.py
    rhub.py
    xai.py
  voice/               # Voice providers
    aliyun.py
    elevenlabs.py
    zai.py
```

## License

See [LICENSE](LICENSE).
