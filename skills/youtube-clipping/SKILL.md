---
name: youtube-clipping
description: Turn long videos into short vertical clips for Sernard's YouTube channel using yt-dlp and AutoClip. Use when Sernard names a channel, a source video, or asks for clips.
---

# YouTube Clipping

Turn a long video into short clips with yt-dlp and AutoClip. These tools are already installed and verified on Beacon's machine (Dec 5, 2026). On Sernard's computer, install the same versions before first use.

## Installed versions (verified)

| Tool | Version |
|---|---|
| Python | 3.12.3 |
| FFmpeg | 8.1.2 (system) |
| yt-dlp | 2026.08.19 |
| AutoClip (`autoclip-mcp` from PyPI) | 1.6.8 |

Environment on Beacon's machine: `~/workspace/clipping/.venv` — activate with `source ~/workspace/clipping/.venv/bin/activate`.

## Before the first real clip, one of these must be true

1. **An LLM API key for moment-picking** — AutoClip's `run` / `produce` uses a cloud model to choose the viral moments. Supported providers: DashScope (Qwen, the default), OpenAI, Gemini, DeepSeek, Seed, Kimi, GLM, Grok, and others. The software is free; model calls are billed by the provider. Sernard supplies the key — never store it in this repo.
2. **Zero-key mode** — `autoclip ingest` transcribes locally and outputs subtitles + a project_id; an agent reads the transcript, picks the moments, and `autoclip render` cuts them from a JSON plan. Catch: Whisper is NOT installed yet and is needed for videos without subtitles. Install it before using zero-key mode on a subtitle-less video.
3. **A first source video** — must be Sernard's own, CC BY, public-domain, or otherwise licensed for reuse, with the license verified per clip.

## Commands

With an API key configured (`export AUTOCLIP_API_KEY=<key>` and a provider chosen):

```bash
source ~/workspace/clipping/.venv/bin/activate
autoclip run <video-file-or-URL> --json
```

Zero-key path (once Whisper is in place, or if the video already has subtitles):

```bash
source ~/workspace/clipping/.venv/bin/activate
autoclip ingest <video-file-or-URL>
# read the transcript, pick moments, write a JSON cut plan
autoclip render <project_id> --plan <plan.json>
```

Finished clips land in AutoClip's data dir (`~/.local/share/AutoClip`). `autoclip list` and `autoclip show <project_id>` show projects and file paths.

## Standing rules

- **License rule (non-negotiable):** only Sernard's own footage, CC BY footage (with credit), or public-domain footage. Posted/public to watch does not mean free to use. Verify the license line on each source page before cutting, check any music separately, and credit the source.
- Do NOT upgrade yt-dlp inside the venv without expecting AutoClip to pin it back to 2026.08.19.
- Postiz (the scheduler from the same Nick Saraev reel) is NOT installed — self-hosting needs Postgres/Redis/Temporal. Upload clips to YouTube manually for now.
- Still needed from Sernard before a first clip: channel name, first video, and the LLM-key-or-Whisper decision.
