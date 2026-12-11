#!/usr/bin/env python3
"""Faceless video pipeline: script JSON -> ElevenLabs voiceover (Sernard's clone)
-> branded graphic scenes -> burned-in captions -> finished MP4 + thumbnail + description.

Usage:  python3 make_video.py path/to/script.json [--out DIR]

No API key is read here: requests to api.elevenlabs.io get the key injected by the
environment's network proxy. Never put a key in this file or in a script JSON.

Visuals are original graphics only (text on branded backgrounds). No movie clips,
no third-party footage, no AI likenesses of real people.
"""
import argparse, base64, json, os, subprocess, sys, textwrap, urllib.error, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter

VOICE_ID = "biKLewnnByK5HKygUg3x"  # "BigSub" - Sernard's own ElevenLabs clone
MODEL_ID = "eleven_multilingual_v2"
API = "https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128"

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# Brand palettes per channel: (background top, background bottom, accent)
BRANDS = {
    "movie-man": ("#12091f", "#3a0d14", "#f5c518"),
    "jarvis": ("#06121f", "#0b2a3d", "#2ee6a6"),
    "default": ("#111111", "#2b2b2b", "#ffcc00"),
}
SIZES = {"long": (1920, 1080), "short": (1080, 1920)}


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def tts(text, voice, out_mp3, out_align):
    """Generate speech with character timestamps. Cached: skips if files exist."""
    if os.path.exists(out_mp3) and os.path.exists(out_align):
        return json.load(open(out_align))
    body = json.dumps({"text": text, "model_id": MODEL_ID,
                       "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}).encode()
    req = urllib.request.Request(API.format(voice=voice), data=body, method="POST",
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:500]
        if "quota" in detail.lower():
            sys.exit(f"ELEVENLABS_QUOTA_EXCEEDED: out of ElevenLabs credits. {detail}")
        sys.exit(f"ELEVENLABS_ERROR {e.code}: {detail}")
    open(out_mp3, "wb").write(base64.b64decode(data["audio_base64"]))
    align = data.get("alignment") or data.get("normalized_alignment")
    json.dump(align, open(out_align, "w"))
    return align


def duration(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "default=nw=1:nk=1", path])
    return float(out)


def caption_chunks(align, words_per_chunk):
    """Group characters into words, words into timed caption chunks."""
    chars, starts, ends = align["characters"], align["character_start_times_seconds"], align["character_end_times_seconds"]
    words, cur, ws = [], "", None
    for c, s, e in zip(chars, starts, ends):
        if c.isspace():
            if cur:
                words.append((cur, ws, last_e))
            cur, ws = "", None
            continue
        if ws is None:
            ws = s
        cur += c
        last_e = e
    if cur:
        words.append((cur, ws, last_e))
    chunks = []
    for i in range(0, len(words), words_per_chunk):
        grp = words[i:i + words_per_chunk]
        chunks.append((" ".join(w for w, _, _ in grp), grp[0][1], grp[-1][2]))
    return chunks


def ass_time(t):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def write_ass(chunks, path, size, fmt, accent):
    w, h = size
    fs = 78 if fmt == "short" else 56
    margin_v = 360 if fmt == "short" else 70
    r, g, b = hex2rgb(accent)
    hi = f"&H00{b:02X}{g:02X}{r:02X}"
    lines = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {w}", f"PlayResY: {h}", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginV",
        f"Style: Cap,DejaVu Sans,{fs},&H00FFFFFF,&H00000000,&H80000000,-1,5,2,2,{margin_v}", "",
        "[Events]", "Format: Layer, Start, End, Style, Text",
    ]
    for text, s, e in chunks:
        words = text.split()
        if words:  # highlight the last word in the brand accent
            words[-1] = "{\\c" + hi + "}" + words[-1] + "{\\c&H00FFFFFF&}"
        lines.append(f"Dialogue: 0,{ass_time(s)},{ass_time(e + 0.05)},Cap,{' '.join(words)}")
    open(path, "w").write("\n".join(lines) + "\n")


def gradient(size, top, bottom):
    w, h = size
    img = Image.new("RGB", size)
    t, b = hex2rgb(top), hex2rgb(bottom)
    d = ImageDraw.Draw(img)
    for y in range(h):
        f = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(t[i] + (b[i] - t[i]) * f) for i in range(3)))
    return img


def fit_text(draw, text, font_path, max_w, max_size, min_size, max_lines):
    for size in range(max_size, min_size - 1, -4):
        font = ImageFont.truetype(font_path, size)
        avg = draw.textlength("abcdefghijklmnopqrstuvwxyz", font=font) / 26
        wrapped = textwrap.wrap(text, width=max(8, int(max_w / avg)))
        if len(wrapped) <= max_lines and all(draw.textlength(l, font=font) <= max_w for l in wrapped):
            return font, wrapped
    font = ImageFont.truetype(font_path, min_size)
    return font, textwrap.wrap(text, width=max(8, int(max_w / (min_size * 0.55))))[:max_lines]


def render_scene(scene, size, brand, channel_label, idx, total, path):
    top, bottom, accent = brand
    w, h = size
    img = gradient(size, top, bottom)
    d = ImageDraw.Draw(img)
    pad = int(w * 0.08)
    # accent bar + channel label
    d.rectangle([pad, int(h * 0.12), pad + int(w * 0.12), int(h * 0.12) + 12], fill=hex2rgb(accent))
    lab = ImageFont.truetype(FONT_BOLD, int(min(w, h) * 0.035))
    d.text((pad, int(h * 0.12) + 30), channel_label.upper(), font=lab, fill=hex2rgb(accent))
    # big number tag (e.g. ranking position)
    y = int(h * 0.30) if h > w else int(h * 0.30)
    if scene.get("tag"):
        tf = ImageFont.truetype(FONT_BOLD, int(min(w, h) * 0.16))
        d.text((pad, y), scene["tag"], font=tf, fill=hex2rgb(accent))
        y += int(min(w, h) * 0.20)
    font, lines = fit_text(d, scene["show"], FONT_BOLD, w - 2 * pad, int(min(w, h) * 0.11),
                           int(min(w, h) * 0.05), 4)
    for line in lines:
        d.text((pad, y), line, font=font, fill=(255, 255, 255))
        y += int(font.size * 1.18)
    if scene.get("sub"):
        y += int(font.size * 0.3)
        sf, slines = fit_text(d, scene["sub"], FONT_REG, w - 2 * pad, int(min(w, h) * 0.045),
                              int(min(w, h) * 0.03), 3)
        for line in slines:
            d.text((pad, y), line, font=sf, fill=(210, 210, 210))
            y += int(sf.size * 1.3)
    # progress dots
    dot = max(8, int(min(w, h) * 0.012))
    for i in range(total):
        x0 = pad + i * dot * 3
        d.ellipse([x0, h - pad, x0 + dot, h - pad + dot],
                  fill=hex2rgb(accent) if i <= idx else (90, 90, 90))
    img.save(path)


def render_thumbnail(meta, brand, path):
    top, bottom, accent = brand
    img = gradient((1280, 720), top, bottom)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1280, 18], fill=hex2rgb(accent))
    font, lines = fit_text(d, meta["thumbnail_text"].upper(), FONT_BOLD, 1150, 170, 80, 2)
    total_h = len(lines) * int(font.size * 1.1)
    y = (720 - total_h) // 2
    for i, line in enumerate(lines):
        x = (1280 - d.textlength(line, font=font)) // 2
        d.text((x + 6, y + 6), line, font=font, fill=(0, 0, 0))
        d.text((x, y), line, font=font, fill=hex2rgb(accent) if i == len(lines) - 1 else (255, 255, 255))
        y += int(font.size * 1.1)
    img.save(path)


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def build(script_path, out_root):
    meta = json.load(open(script_path))
    fmt = meta.get("format", "short")
    size = SIZES[fmt]
    brand = BRANDS.get(meta.get("channel"), BRANDS["default"])
    voice = meta.get("voice_id", VOICE_ID)
    out = os.path.join(out_root, meta["slug"])
    work = os.path.join(out, "work")
    os.makedirs(work, exist_ok=True)
    scenes = meta["scenes"]
    segs = []
    for i, sc in enumerate(scenes):
        mp3, al = os.path.join(work, f"s{i:02d}.mp3"), os.path.join(work, f"s{i:02d}.json")
        align = tts(sc["say"], voice, mp3, al)
        dur = duration(mp3) + 0.35
        png = os.path.join(work, f"s{i:02d}.png")
        render_scene(sc, size, brand, meta.get("channel_label", ""), i, len(scenes), png)
        ass = os.path.join(work, f"s{i:02d}.ass")
        write_ass(caption_chunks(align, 3 if fmt == "short" else 6), ass, size, fmt, brand[2])
        seg = os.path.join(work, f"s{i:02d}.mp4")
        frames = int(dur * 30)
        vf = (f"scale={size[0]*2}:{size[1]*2},zoompan=z='min(1+0.0006*on,1.08)':d={frames}"
              f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={size[0]}x{size[1]}:fps=30,"
              f"ass={ass},format=yuv420p")
        run(["ffmpeg", "-y", "-loop", "1", "-i", png, "-i", mp3, "-vf", vf, "-t", f"{dur:.2f}",
             "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "192k",
             "-ar", "44100", "-af", "apad", "-shortest", seg])
        segs.append(seg)
    lst = os.path.join(work, "concat.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(s)}'\n" for s in segs))
    final = os.path.join(out, f"{meta['slug']}.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", final])
    render_thumbnail(meta, brand, os.path.join(out, "thumbnail.png"))
    desc = [meta["title"], "", meta.get("description", "")]
    if meta.get("jarvis_cta"):
        desc += ["", "Free sports research sample: https://jarvissportsai.com"]
    if meta.get("sources"):
        desc += ["", "Sources:"] + [f"- {s}" for s in meta["sources"]]
    desc += ["", "Voiceover generated with AI (creator's own voice). Visuals are original graphics."]
    open(os.path.join(out, "description.txt"), "w").write("\n".join(desc) + "\n")
    print(f"{final}  ({duration(final):.1f}s)")
    return final


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "voiceovers"))
    a = ap.parse_args()
    build(a.script, os.path.abspath(a.out))
