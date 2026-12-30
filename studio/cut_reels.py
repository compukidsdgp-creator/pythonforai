"""Makes the three vertical reels (1080x1920) of a video from studio/reels/<id>.json.

    python3 studio/cut_reels.py <id> <out folder> [--only N] [--stills] [--estimate]

The owner's structure (27 Dec 2026), checked for every reel; one that breaks it is not made:
  0-3 s hook (result, failure or claim), to 12 s problem, to 28 s quick win, then cliffhanger and call to action,
  and an end card for the last 2-3 s. 25-45 s in all, a new shot at least every 2.5 s, no silence, English text always on.
Lines: say[0] hook, [1:3] problem, [3:6] quick win, [6] cliffhanger, [7] call to action. The picture comes straight from
the video's own scenes (studio/templates), so close-ups stay sharp. A view is [scene+seconds, crop x, y, w, h (or two crops), and maybe the seconds after which the picture stops moving]."""
import base64, html, io, json, math, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import clips as C, render
SR, FPS = render.SR, 25
W, H, PY, PH = 1080, 1920, 500, 960
GAP, SHOT, END = 0.14, 2.4, 2.6
BG = (0x3b, 0x21, 0x14)                       # the slides' own blue, as BGR


def tight(a):
    """Shorten pauses inside a line to a quarter of a second."""
    win = int(.02 * SR); n = len(a) // win; loud = np.abs(a[:n * win]).reshape(n, win).max(1) > .02; keep, run = [], 0
    for i, on in enumerate(loud):
        run = 0 if on else run + 1
        if run <= 12: keep.append(a[i * win:(i + 1) * win])
    return np.concatenate(keep) if keep else a


def speech(spec, reel, estimate=False):
    out = []
    for k, text in enumerate(reel["say"]):
        a, sr = render._clip(HERE / "voice" / spec["id"], C.key(spec.get("voice", "rohit"), text))
        if a is None:
            if not estimate: raise ValueError(f"reel {reel['n']}: line {k + 1} has no recording yet")
            a = np.full(int(SR * len(text) * .073), .1, np.float32)
        else: a = tight(render.trim(render.resample(a, sr))); a = a / max(1e-6, np.abs(a).max()) * .89
        out.append(a)
    return out


def faster(a, f):
    if f <= 1.005: return a
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={f:.4f}", "-f", "f32le", "-"], input=a.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def plan(spec, reel, estimate=False):
    """→ (voice clips, start of each line, start of the end card, length). Speeds a part up by at most 15 % to meet the structure."""
    v = speech(spec, reel, estimate); L = lambda i: len(v[i]) / SR; fit = lambda ids, room: max(1, sum(map(L, ids)) / room)
    for ids, room in (((0,), 2.95), ((1, 2), 8.7), ((3, 4, 5), 15.4), ((6, 7), 13.5)):
        f = fit(ids, room)
        if f > 1.15: raise ValueError(f"reel {reel['n']}: lines {[i + 1 for i in ids]} are too long ({sum(map(L, ids)):.1f} s, room {room})")
        for i in ids: v[i] = faster(v[i], f)
    t, at, gap = .05, [], reel.get("gap", GAP)          # a very short reel may breathe a little longer
    for a in v: at.append(round(t, 3)); t += len(a) / SR + gap
    total = t - gap + .75; return v, at, round(total - END, 3), round(total, 3)


def check(reel, at, end, total, cuts):
    bad = []
    if at[1] > 3.3: bad.append(f"hook ends at {at[1]:.1f} s")
    if at[3] > 12.6: bad.append(f"problem ends at {at[3]:.1f} s")
    if at[6] > 28.6: bad.append(f"quick win ends at {at[6]:.1f} s")
    if not 25 <= total <= 45: bad.append(f"{total:.0f} s long")
    if not 2 <= total - end <= 3.01: bad.append("end card length")
    long = max(b - a for a, b in zip(cuts, cuts[1:] + [end]))
    if long > 2.55: bad.append(f"a shot of {long:.1f} s")
    if bad: raise ValueError(f"reel {reel['n']}: " + ", ".join(bad))


def shots(reel, views, scenes, at, end):
    """[(start, end, line, source time, crops, zoomed in?)]. Every line opens on a new shot."""
    start, out, seen = {s["id"]: s["start"] for s in scenes}, [], {}
    for k in range(7):
        a, b = at[k] if k else 0, at[k + 1]; n = max(math.ceil((b - a) / SHOT), min(len(reel["shots"][k]), int((b - a) / 1.3)), 1); d = (b - a) / n
        for j in range(n):
            name = reel["shots"][k][j % len(reel["shots"][k])]; t, c = views[name][0], views[name][1]; sc, off = t.split("+"); used = seen.get(name, 0); seen[name] = used + 1
            out.append((round(a + j * d, 3), round(a + (j + 1) * d, 3), k, start[sc] + float(off), [c] if not isinstance(c[0], list) else c, used % 2 == 1, (views[name] + [99])[2]))
    a = at[7]; n = max(len(reel["shots"][7]) if end - a > 2 else 1, math.ceil((end - a) / SHOT)); d = (end - a) / n          # the call to action shows the finished result again
    for j in range(n if end - a > .4 else 0):
        q = views[reel["shots"][7][j % len(reel["shots"][7])]]; t, c = q[:2]; sc, off = t.split("+"); out.append((round(a + j * d, 3), round(a + (j + 1) * d, 3), 7, start[sc] + float(off), [c] if not isinstance(c[0], list) else c, j % 2 == 1, (q + [99])[2]))
    if end - a <= .4: out[-1] = out[-1][:1] + (end,) + out[-1][2:]
    return out


CSS = """*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;font-family:Inter,'Noto Color Emoji',sans-serif;color:#fff;letter-spacing:-.025em;overflow:hidden;background:linear-gradient(#0a1530,#14213b 26%,#14213b 76%,#0a1530)}
.br{position:absolute;left:64px;top:112px;display:flex;align-items:center;gap:16px;font-weight:700;font-size:38px}.br img{height:58px}b{color:#ffd43b;font-weight:inherit}
h1{position:absolute;left:64px;right:64px;top:200px;height:270px;display:flex;align-items:center;font-size:104px;line-height:1.03;font-weight:850;text-wrap:balance}
.y{color:#ffd43b}.e{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;padding-top:430px;text-align:center}.e img{height:300px}.e h2{font-size:112px;font-weight:850;margin-top:26px}
.e p{font-size:84px;font-weight:800;line-height:1.1;margin-top:110px}.e i{font-style:normal;margin-top:52px;background:#ffd43b;color:#0a1530;border-radius:28px;padding:26px 48px;font-size:60px;font-weight:800}"""


def pages(reel, b):
    """The still parts: one page per line (text at the top, room for the picture) and the end card."""
    import cv2
    logo = "data:image/png;base64," + base64.b64encode((HERE / "assets/brand/logo_v2.png").read_bytes()).decode(); pg = b.new_page(viewport={"width": W, "height": H}); out = []
    def shot(body):
        pg.set_content(f"<style>{CSS}</style>{body}"); pg.wait_for_timeout(120)
        for s in (104, 96, 88, 80):
            if pg.evaluate("(()=>{const h=document.querySelector('h1');if(!h)return 1;const r=document.createRange();r.selectNodeContents(h);const b=r.getBoundingClientRect();return b.height<=285&&b.width<=952})()"): break
            pg.evaluate(f"document.querySelector('h1').style.fontSize='{s - 8}px'")
        else: raise ValueError(f"reel {reel['n']}: a text does not fit")
        out.append(cv2.imdecode(np.frombuffer(pg.screenshot(), np.uint8), 1))
    for k, t in enumerate(reel["screen"]):
        shot(f"<div class=br><img src='{logo}'><span>Python for <b>AI</b></span></div><h1 class='{'y' if k in (0, 7) else ''}'><span>{html.escape(t)}</span></h1>")
    shot(f"<div class=e><img src='{logo}'><h2>Python for <b>AI</b></h2><p>Watch the full video</p><i>On YouTube, with free code</i></div>"); pg.close(); return out


def panel(raw, crops, z, big):
    """Place the captured crops in the picture area. z = slow push-in, big = closer second look."""
    import cv2
    if len(crops) > 1:
        hs = (PH - 30) // 2; p = np.full((PH, W, 3), BG, np.uint8)
        for i, im in enumerate(raw):
            k = min((W - 60) / im.shape[1], hs / im.shape[0]) * z; im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); im = im[max(0, (im.shape[0] - hs) // 2):][:hs]
            x, y = (W - im.shape[1]) // 2, i * (hs + 30) + (hs - im.shape[0]) // 2; x0 = max(0, -x); im = im[:, x0:x0 + W]; p[y:y + im.shape[0], max(0, x):max(0, x) + im.shape[1]] = im
        return p
    im = raw[0]; h, w = im.shape[:2]; k = min(W / w, PH / h) * z * (1.14 if big and h / w > .7 else 1)
    m = np.float32([[k, 0, W / 2 - k * w / 2], [0, k, PH / 2 - k * h / 2]])
    return cv2.warpAffine(im, m, (W, PH), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC, borderValue=BG)


def sound(v, at, end, total):
    n = int(total * SR); a = np.zeros(n, np.float32)
    for c, t in zip(v, at): i = int(t * SR); a[i:i + len(c)] += c[:n - i]
    a = render.add_music(np.concatenate([a, np.zeros(3 * SR, np.float32)]), level=.2)[:n]          # so the music does not fade under the end card
    for t, kind, g in ((0, "impact", .55), (at[1] - .1, "swish", .8), (at[3] - .15, "whoosh", .8), (at[5], "ding", .7), (at[6] - .15, "whoosh", .8), (end - .1, "swish", .8), (end + .25, "ding", .8)):
        s = render._sfx(kind) * g; i = max(0, int(t * SR)); s = s[:n - i]; a[i:i + len(s)] += s          # the long videos' own sounds
    f = int(.25 * SR); a[-f:] *= np.linspace(1, 0, f); return np.clip(a, -.98, .98).astype(np.float32)


def make(spec, reel, views, scenes, out, b, src, stills=False, estimate=False):
    import cv2, soundfile as sf
    v, at, end, total = plan(spec, reel, estimate); sh = shots(reel, views, scenes, at, end); check(reel, at, end, total, [s[0] for s in sh]); base = pages(reel, b)
    print(f"reel {reel['n']}: {total:.1f} s, hook to {at[1]:.1f}, problem to {at[3]:.1f}, win to {at[6]:.1f}, end card at {end:.1f}, {len(sh)} shots", flush=True)
    cache = {}
    def grab(t, crops, first):
        r = render.seek(src, t); key = (r["sig"], str(crops))
        if r["anim"] or first or cache.get("k") != key:
            if first:          # after a jump, Chrome may not have drawn every part of a 3D stage yet
                for _ in range(2): src.screenshot(type="jpeg"); src.wait_for_timeout(150)
            cache.update(k=key, im=[cv2.imdecode(np.frombuffer(src.screenshot(type="jpeg", quality=93, clip=dict(x=x, y=y, width=w, height=h)), np.uint8), 1) for x, y, w, h in crops])
        return cache["im"]
    def frame(t):
        if t >= end: return base[-1]
        i = max(j for j, s in enumerate(sh) if s[0] <= t + 1e-6 or j == 0); a, z, k, at0, crops, big, stop = sh[i]; first = cache.get("shot") != i; cache["shot"] = i; e = t - a
        im = base[k].copy(); im[PY:PY + PH] = panel(grab(at0 + min(e, stop), crops, first), crops, 1 + .05 * e / max(.1, z - a), big); t0 = t - (at[k] if k else 0)
        if 0 <= t0 < .16 and k: d = int(34 * (1 - t0 / .16)); im[200 + d:PY - 10, :] = base[k][200:PY - 10 - d, :]; im[200:200 + d] = base[k][195:196]
        return im
    if stills:
        W2 = 216; ts = [s[0] + (s[1] - s[0]) * .6 for s in sh] + [end + .5]; S = np.zeros((384 * math.ceil(len(ts) / 10), W2 * 10, 3), np.uint8)
        for i, t in enumerate(ts): S[i // 10 * 384:][:384, i % 10 * W2:][:, :W2 - 4] = cv2.resize(frame(t), (W2 - 4, 384), interpolation=cv2.INTER_AREA)
        cv2.imwrite(str(out), S); return total
    wav = Path(out).with_suffix(".wav"); sf.write(wav, sound(v, at, end, total), SR)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav), "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                           "-c:v", "libx264", "-profile:v", "high", "-preset", "medium", "-crf", "20", "-g", "50", "-flags", "+cgop", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    for i in range(int(total * FPS)): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close()
    if ff.wait(): raise ValueError("ffmpeg stopped")
    wav.unlink(); return probe(out)


def probe(f):
    r = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(f)]))
    v = next(s for s in r["streams"] if s["codec_type"] == "video"); a = [s for s in r["streams"] if s["codec_type"] == "audio"]; d = float(r["format"]["duration"])
    if (v["width"], v["height"], v["codec_name"]) != (W, H, "h264") or not a or not 25 <= d <= 45 or int(r["format"]["size"]) > 95e6: raise ValueError(f"{Path(f).name} does not meet the platforms' rules")
    return d


def captions(spec, n):
    """The spoken lines of reel n, shaped like the scenes that texts.srt() reads."""
    reel = next(r for r in load(spec["id"])["reels"] if r["n"] == n); v, at, _, _ = plan(spec, reel)
    return [{"steps": at, "lens": [len(a) / SR for a in v], "texts": reel["say"]}]


def load(vid): return json.loads((HERE / "reels" / f"{vid}.json").read_text(encoding="utf-8"))


def main():
    a = sys.argv[1:]; vid, out = a[0], Path(a[1]); out.mkdir(parents=True, exist_ok=True); est = "--estimate" in a
    spec, d = render.load(vid), load(vid); scenes, _, _ = render.timeline(spec)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); src = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=2); f = out / "page.html"; f.write_text(render.page_html(vid, scenes), encoding="utf-8"); render.prepare(vid, out); src.goto(f.resolve().as_uri()); render.pictures_ready(src); src.wait_for_timeout(500)
        for r in d["reels"]:
            if "--only" in a and str(r["n"]) != a[a.index("--only") + 1]: continue
            make(spec, r, d["views"], scenes, out / f"{vid}_reel{r['n']}.{'jpg' if '--stills' in a else 'mp4'}", b, src, "--stills" in a, est)
        b.close()


if __name__ == "__main__": main()
