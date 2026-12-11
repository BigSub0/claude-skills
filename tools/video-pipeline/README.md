# Faceless video pipeline

`make_video.py` turns a script JSON into a finished video with no human editing:

1. Voiceover — ElevenLabs, Sernard's own clone "BigSub" (`biKLewnnByK5HKygUg3x`). The API key is injected by the cloud environment's network proxy; never put a key in code or scripts.
2. Visuals — original branded text graphics (Pillow), slow zoom. No movie clips, no third-party footage, no AI likenesses of real people.
3. Captions — word-timed from ElevenLabs timestamps, burned in (last word highlighted).
4. Output — `voiceovers/<slug>/<slug>.mp4`, `thumbnail.png`, `description.txt` (sources + AI-voice disclosure). Output folder is gitignored.

```bash
python3 tools/video-pipeline/make_video.py content/movie-man/2026-12-15-dunesday-short.json
```

Script JSON: `channel` (movie-man | jarvis | other), `channel_label`, `slug`, `format` (short = 1080x1920, long = 1920x1080), `title`, `thumbnail_text`, `description`, `jarvis_cta` (bool), `sources` (list), `scenes` [{`say` (read aloud), `show` (headline), `sub` (optional), `tag` (optional big number)}].

Voiceover is cached per scene: re-running does not spend ElevenLabs credits again unless the `work/` folder is deleted.

Rules: every fact in a script is verified live the same day and listed in `sources`. Jarvis content is research only — never a pick, never a sportsbook line.
