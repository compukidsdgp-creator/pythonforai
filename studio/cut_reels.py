"""Cuts the vertical reels (1080x1920) of one finished video, from studio/reels/<id>.json.

    python3 studio/cut_reels.py <id> <video.mp4> <out folder> [--only N] [--stills]

Each reel uses whole spoken lines, so no sentence is ever cut. A line has a crop [x, y, width, height] in the 1920x1080
picture and one short English point.
"hold": N shows the finished picture of line N of that scene while the line is spoken, so no reel opens on an empty slide. Voice, music and sounds come from the finished video itself."""
import base64, html, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PW, PH, PY = 1080, 760, 500                     # the picture panel: width, height, top
FPS, MIN, MAX = 30, 10, 58


def segments(reel, scenes, total):
    """[(start, end, crop, time of the held picture or None)]. Neighbouring lines join without a gap."""
    by, out = {s["id"]: s for s in scenes}, []
    for ln in reel["lines"]:
        s, i = by[ln["scene"]], ln["line"]
        a = max(0, s["steps"][i] - (0.15 if i else min(0.35, s["steps"][i] - s["start"] + 0.0)))
        end = s["steps"][i + 1] - 0.15 if i + 1 < len(s["steps"]) else min(s["end"] - 0.1, s["steps"][i] + s["lens"][i] + 0.9)
        out.append((round(a, 3), round(min(end, total), 3), ln["crop"], round(s["steps"][ln["hold"]] + s["lens"][ln["hold"]] - 0.25, 3) if "hold" in ln else None))
    d = sum(b - a for a, b, *_ in out)
    if not MIN <= d <= MAX: raise ValueError(f"reel {reel['n']} would be {d:.0f} seconds")
    return out


def overlay_html(headline, point):
    logo = base64.b64encode((HERE / "assets/brand/logo_v2.png").read_bytes()).decode()
    e = html.escape
    return f"""<style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;font-family:Inter,'Noto Color Emoji',sans-serif;color:#fff;letter-spacing:-.02em;overflow:hidden}}
.b{{position:absolute;left:0;width:1080px;background:#0f1d3a}}.t{{top:0;height:{PY}px;background:linear-gradient(#0a1530,#132347)}}.d{{top:{PY+PH}px;height:{1920-PY-PH}px;background:linear-gradient(#132347,#0a1530)}}
.br{{position:absolute;left:64px;top:128px;display:flex;align-items:center;gap:16px;font-weight:700;font-size:38px}}.br img{{height:58px}}.br b{{color:#ffd43b}}
h1{{position:absolute;left:64px;right:64px;bottom:40px;font-size:84px;line-height:1.06;font-weight:800;text-wrap:balance}}
p{{position:absolute;left:64px;right:120px;top:52px;font-size:62px;line-height:1.16;font-weight:700;color:#ffd43b;text-wrap:balance}}
.l{{position:absolute;left:0;width:1080px;height:4px;background:#2c4570}}</style>
<div class="b t"><div class="br"><img src="data:image/png;base64,{logo}"><span>Python for <b>AI</b></span></div><h1>{e(headline)}</h1></div>
<div class="b d"><p>{e(point)}</p></div><div class="l" style="top:{PY-4}px"></div><div class="l" style="top:{PY+PH}px"></div>"""


def overlays(reel, folder):
    from playwright.sync_api import sync_playwright
    out = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for i, ln in enumerate(reel["lines"]):
            pg.set_content(overlay_html(reel["headline"], ln["point"])); pg.wait_for_timeout(150)
            if pg.evaluate("document.querySelector('h1').offsetHeight>290||document.querySelector('p').offsetHeight>225"):
                raise ValueError(f"reel {reel['n']}: the text does not fit")
            f = Path(folder) / f"o{reel['n']}_{i}.png"; pg.screenshot(path=str(f), omit_background=True); out.append(f)
        b.close()
    return out


def pieces(c):
    """One or two crops [x, y, w, h], stacked in the panel and each as large as fits: [(x, y, w, h, new w, new h, left, top)]"""
    c = [c] if isinstance(c[0], int) else c; out, gap = [], 24 if len(c) > 1 else 0; room = (PH - gap * (len(c) - 1)) / len(c)
    for x, y, w, h in c:
        if min(x, y) < 0 or x + w > 1920 or y + h > 1080: raise ValueError("a crop leaves the picture")
        k = min(PW / w, room / h); out.append([x, y, w, h, int(w * k) // 2 * 2, int(h * k) // 2 * 2])
    top = PY + (PH - sum(o[5] for o in out) - gap * (len(c) - 1)) // 2
    for o in out: o += [(PW - o[4]) // 2, top]; top += o[5] + gap
    return out


def picture(i, c, d, src):
    """ffmpeg steps: the crops of input i on a 1080x1920 page, as [v<i>]."""
    p = pieces(c); s = [f"color=0x14213b:s=1080x1920:r={FPS}:d={d:.3f}[p{i}_0]", f"{src},split={len(p)}" + "".join(f"[s{i}_{j}]" for j in range(len(p)))]
    for j, (x, y, w, h, nw, nh, l, t) in enumerate(p):
        s += [f"[s{i}_{j}]crop={w}:{h}:{x}:{y},scale={nw}:{nh}:flags=lanczos,setsar=1[c{i}_{j}]", f"[p{i}_{j}][c{i}_{j}]overlay={l}:{t}:shortest=1[" + (f"v{i}]" if j == len(p) - 1 else f"p{i}_{j+1}]")]
    return s


def cut(reel, video, scenes, total, out, work):
    seg, png = segments(reel, scenes, total), overlays(reel, work)
    cmd, f = ["ffmpeg", "-y", "-loglevel", "error"], []
    held = [(i, s[3]) for i, s in enumerate(seg) if s[3] is not None]
    for a, b, *_ in seg: cmd += ["-ss", str(a), "-t", str(round(b - a, 3)), "-i", str(video)]
    for p in png: cmd += ["-i", str(p)]
    for _, t in held: cmd += ["-ss", str(t), "-t", "0.1", "-i", str(video)]
    for i, (a, b, c, _) in enumerate(seg):
        d = b - a; k = next((n for n, h in enumerate(held) if h[0] == i), None)
        src = f"[{i}:v]fps={FPS}" if k is None else f"[{2*len(seg)+k}:v]trim=end_frame=1,loop=loop=-1:size=1,fps={FPS},setpts=N/{FPS}/TB,trim=duration={d:.3f}"
        f += picture(i, c, d, src); f.append(f"[v{i}][{len(seg)+i}:v]overlay=0:0,format=yuv420p,setpts=PTS-STARTPTS[w{i}]")
        f.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.06,afade=t=out:st={d-0.08:.3f}:d=0.08,asetpts=PTS-STARTPTS[a{i}]")
    f.append("".join(f"[w{i}][a{i}]" for i in range(len(seg))) + f"concat=n={len(seg)}:v=1:a=1[v][a]")
    subprocess.run(cmd + ["-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high", "-preset", "medium", "-crf", "20", "-g", "60", "-flags", "+cgop",
                          "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", str(out)], check=True)
    probe(out)


def probe(f):
    r = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(f)]))
    v = next(s for s in r["streams"] if s["codec_type"] == "video"); a = [s for s in r["streams"] if s["codec_type"] == "audio"]; d = float(r["format"]["duration"])
    if (v["width"], v["height"], v["codec_name"]) != (1080, 1920, "h264") or not a or not MIN <= d <= 60 or int(r["format"]["size"]) > 95e6: raise ValueError(f"{Path(f).name} does not meet the platforms' rules")
    return d


def main():
    a = sys.argv[1:]; vid, video, out = a[0], a[1], Path(a[2]); out.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(HERE)); import render
    spec = render.load(vid); scenes, total, _ = render.timeline(spec, HERE / "voice" / vid)
    length = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]))
    if abs(length - total) > 1.5: sys.exit(f"The video ({length:.0f} s) and its script ({total:.0f} s) do not match")
    work = out / "work"; work.mkdir(exist_ok=True)
    for r in json.loads((HERE / "reels" / f"{vid}.json").read_text(encoding="utf-8"))["reels"]:
        if "--only" in a and str(r["n"]) != a[a.index("--only") + 1]: continue
        f = out / f"{vid}_reel{r['n']}.mp4"; cut(r, video, scenes, total, f, work); print(f"{f.name}: {probe(f):.1f} s")


if __name__ == "__main__": main()
