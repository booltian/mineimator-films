"""Study films on YouTube without downloading them: one picture of stills across the whole film, and the seconds viewers replay most.

uv run --with yt-dlp --with pillow python study.py search "monster school minecraft animation" [how many]
uv run --with yt-dlp --with pillow python study.py <folder for the pictures> <link or id> [more links]

It only reads what YouTube shows under its own progress bar: the small preview pictures and the "most replayed" curve.
"""
import email
import io
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8")
DL = [sys.executable, "-m", "yt_dlp", "--no-warnings", "-q"]


def search(words, n=15):
    r = subprocess.run([*DL, "--flat-playlist", "--print", "%(view_count)s|%(duration)s|%(channel)s|%(title)s|%(id)s", f"ytsearch{n}:{words}"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    rows = [x.split("|") for x in r.stdout.splitlines()]
    for v, d, channel, *title, i in sorted(rows, key=lambda x: -int(x[0]) if x[0].isdigit() else 0):
        print(f"{int(v) if v.isdigit() else 0:>13,}  {d:>6} s  {i}  {channel}: {'|'.join(title)}")
    if not rows:
        print("nothing found", r.stderr[-300:])


def cells(f, info):
    """The single pictures out of YouTube's preview sheets."""
    form = next(x for x in info["formats"] if x["format_id"] == info["format_id"])
    w, h = form["width"], form["height"]
    out = []
    for part in email.message_from_bytes(f.read_bytes()).walk():
        if part.get_content_maintype() == "image":
            im = Image.open(io.BytesIO(part.get_payload(decode=True))).convert("RGB")
            out += [im.crop((x, y, x + w, y + h)) for y in range(0, im.height - h + 1, h) for x in range(0, im.width - w + 1, w)]
    return out[:max(1, round(info["duration"] * form["fps"]))], 1 / form["fps"]  # the last sheet has empty places


def study(folder, link, most=50):
    tmp = Path(tempfile.mkdtemp())
    url = link if "/" in link else f"https://www.youtube.com/watch?v={link}"
    r = subprocess.run([*DL, "-f", "sb0/sb1/sb2", "-o", str(tmp / "%(id)s.%(ext)s"), "--write-info-json", "--", url], capture_output=True, text=True, encoding="utf-8", errors="replace")
    data = next(tmp.glob("*.info.json"), None)
    if not data:
        print(f"{link}: {r.stderr.strip()[-300:] or 'nothing came back'}")
        return
    d = json.loads(data.read_text(encoding="utf-8"))
    print(f"\n{d['title']}\n  {d.get('channel')}, {d.get('upload_date')}, {d['duration']} s, {d.get('view_count') or 0:,} views, {d.get('like_count') or 0:,} likes, {d['webpage_url']}")
    heat = d.get("heatmap") or []
    tops = [h for i, h in enumerate(heat) if 2 < i < len(heat) - 1 and h["value"] >= heat[i - 1]["value"] and h["value"] > heat[i + 1]["value"]]
    print("  most replayed:", ", ".join(f"{h['start_time']:.0f} s ({h['value']:.2f})" for h in sorted(tops, key=lambda h: -h["value"])[:6]) or "not shown for this film")
    if d.get("chapters"):
        print("  chapters:", "; ".join(f"{c['start_time']:.0f} s {c['title']}" for c in d["chapters"][:15]))
    if sheet := next((f for f in tmp.iterdir() if f.suffix == ".mhtml"), None):
        pics, step = cells(sheet, d)
        n = min(most, len(pics))
        if n:
            w, h = 192, round(192 * pics[0].height / pics[0].width)
            big = Image.new("RGB", (w * 10, h * -(-n // 10)))
            for i in range(n):
                k = i * len(pics) // n
                im = pics[k].resize((w, h))
                ImageDraw.Draw(im).text((4, 2), f"{k * step:.0f} s", fill="yellow", stroke_width=1, stroke_fill="black")
                big.paste(im, (i % 10 * w, i // 10 * h))
            out = Path(folder) / f"{d['id']}.jpg"
            big.save(out, quality=90)
            print(f"  picture: {out}")
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    if sys.argv[1] == "search":
        search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 15)
    else:
        Path(sys.argv[1]).mkdir(parents=True, exist_ok=True)
        for x in sys.argv[2:]:
            study(sys.argv[1], x)
