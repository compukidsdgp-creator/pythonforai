#!/usr/bin/env python3
"""Render a long video: studio/templates/<id>.html (scenes) + narration clips → MP4 (1920×1080).

    python3 studio/render.py <id> [--voice <dir>] [--out file.mp4] [--fps 25] [--preview t1,t2] [--sting]
    --voice     : folder of clips named by studio/clips.py (default studio/voice/<id>; .opus or .wav)
    --estimate  : no voice yet — estimate each clip's length from its text (for layout previews)
    --fill      : estimate only the clips that are missing (preview a script edit before it is re-voiced)

Timing: each narration clip is followed by a short pause; a scene's items with data-s=<k> appear when clip k starts.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
SR = 44100
GAP, SCENE_GAP, LEAD, TAIL = 0.45, 0.9, 0.8, 1.6
MAX_STILL = 6.0          # seconds with nothing new on screen before the renderer complains (reviewer: keep reveals under ~5 s)


def load(sid):
    return json.loads((HERE / "specs" / f"{sid}.json").read_text(encoding="utf-8"))


def resample(a, sr):
    if sr == SR:
        return a
    x = np.linspace(0, len(a) - 1, int(len(a) * SR / sr))
    return np.interp(x, np.arange(len(a)), a).astype(np.float32)


def trim(a, thr=0.01):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx):
        return a
    return a[max(0, idx[0] - int(0.03 * SR)): idx[-1] + int(0.08 * SR)]


def _clip(folder, k):
    for ext in (".wav", ".opus"):
        f = Path(folder) / f"{k}{ext}"
        if f.exists():
            a, sr = sf.read(f, dtype="float32") if ext == ".wav" else _decode(f)
            return a.mean(axis=1) if a.ndim > 1 else a, sr
    return None, None


def timeline(spec, voice=None, estimate=False, fill=False):
    """Scene timing from the narration. Each step also records its clip length and text, so the engine can light up
    a keyword (data-w) roughly when it is spoken: at its share of the line's characters."""
    import clips as C
    folder = voice or HERE / "voice" / spec["id"]
    clips, scenes, t, missing = [], [], LEAD, []
    for sc in spec["scenes"]:
        steps, lens, texts = [], [], []
        start = t - (LEAD if not scenes else 0)
        for i, item in enumerate(sc["say"]):
            v, text = C.line(item, spec.get("voice", "rohit"))
            a = None
            if not estimate:
                a, sr = _clip(folder, C.key(v, text))
                if a is None:
                    if not fill:
                        sys.exit(f"[pfa] missing clip {C.key(v, text)} ({sc['id']} line {i}) — re-voice, or use --fill")
                    missing.append(f"{sc['id']}_{i}")
                else:
                    a = resample(a, sr) if v == "film" else trim(resample(a, sr))      # a piece of the film keeps its exact length
                    a = a / max(1e-6, np.abs(a).max()) * 0.89
            if a is None:
                a = np.zeros(int(SR * max(2.0, len(text) * 0.075)), np.float32)
            steps.append(round(t, 3))
            lens.append(round(len(a) / SR, 3))
            texts.append(text)
            clips.append((t, a))
            t += len(a) / SR + GAP
        if not steps:                                   # a scene with no narration (end card): one step at its start
            steps, lens, texts = [round(t, 3)], [0], [""]
        t += sc.get("hold", 0) + SCENE_GAP
        scenes.append({"id": sc["id"], "start": round(start, 3), "end": round(t - SCENE_GAP / 2, 3), "steps": steps,
                       "lens": lens, "texts": texts})
    if missing:
        print(f"[pfa] {len(missing)} clip(s) estimated: {', '.join(missing)}")
    total = t + TAIL
    audio = np.zeros(int(total * SR) + SR, np.float32)
    for st, a in clips:
        i = int(st * SR)
        audio[i:i + len(a)] += a
    return scenes, total, audio


BGM = HERE / "assets" / "bgm_loop.mp3"


def add_music(voice, level=0.22, duck=0.4):
    """Mix the channel's background loop under the narration: full level in pauses, `duck` × level while speaking,
    2 s fade-in and 3 s fade-out. Owner approved the loop on 21 Dec 2026."""
    if not BGM.exists():
        return voice
    m, sr = sf.read(str(BGM), dtype="float32") if BGM.suffix == ".wav" else _decode(BGM)
    if m.ndim > 1:
        m = m.mean(axis=1)
    m = resample(m, sr)
    m = np.tile(m, int(np.ceil(len(voice) / len(m))) + 1)[:len(voice)]
    env = np.abs(voice)
    win = int(0.25 * SR)
    env = np.convolve(env, np.ones(win) / win, mode="same")
    speaking = np.clip(env / 0.02, 0, 1)
    g = level * (1 - (1 - duck) * speaking)
    n = len(voice)
    fade = np.minimum(np.minimum(np.arange(n) / (2 * SR), 1), np.minimum((n - np.arange(n)) / (3 * SR), 1))
    out = voice + m / max(1e-6, np.abs(m).max()) * 0.5 * g * fade
    return np.clip(out, -0.98, 0.98).astype(np.float32)


def _decode(path):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, np.float32).copy(), SR


def _sfx(kind):
    """Small synthesized sound effects for transitions (no third-party samples)."""
    from scipy import signal
    rng = np.random.default_rng(7)
    def env(n, a, d):                                   # attack then exponential-ish release
        x = np.arange(n) / SR
        return np.minimum(x / a, 1) * np.exp(-np.maximum(x - a, 0) / d)
    if kind in ("whoosh", "swish"):
        dur = 1.3 if kind == "whoosh" else 0.45
        n = int(dur * SR); noise = rng.standard_normal(n).astype(np.float32)
        lo = signal.sosfilt(signal.butter(2, [300, 1800], "bandpass", fs=SR, output="sos"), noise)
        hi = signal.sosfilt(signal.butter(2, [1800, 7000], "bandpass", fs=SR, output="sos"), noise)
        x = np.linspace(0, 1, n); mix = np.sin(np.pi * x) ** 2
        out = (lo * (1 - x) + hi * x) * mix
        return (out / np.abs(out).max() * (0.33 if kind == "whoosh" else 0.22)).astype(np.float32)
    if kind == "impact":
        n = int(1.8 * SR); t = np.arange(n) / SR
        f = 70 * np.exp(-t * 2.2) + 38
        boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.005, 0.45)
        crack = signal.sosfilt(signal.butter(2, 2500, "highpass", fs=SR, output="sos"), rng.standard_normal(n)) * env(n, 0.002, 0.06)
        out = boom * 0.9 + crack * 0.25
        return (out / np.abs(out).max() * 0.55).astype(np.float32)
    if kind == "riser":
        n = int(1.2 * SR); t = np.arange(n) / SR
        f = 180 + 700 * (t / t[-1]) ** 2
        tone = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        out = tone * (t / t[-1]) ** 2
        return (out / np.abs(out).max() * 0.16).astype(np.float32)
    if kind == "alarm":                                 # the same six tones as projects/upi-shield/build_it/sign.py
        n = int(4800 / 22050 * SR); x = np.arange(n) / SR
        return np.concatenate([.2 * np.sin(2 * np.pi * f * x) * np.minimum(1, np.minimum(x, x[::-1]) / .0136) for f in (988, 698) * 3]).astype(np.float32)
    if kind == "ding":
        n = int(0.9 * SR); t = np.arange(n) / SR
        out = (np.sin(2 * np.pi * 1318 * t) + 0.4 * np.sin(2 * np.pi * 2637 * t)) * env(n, 0.004, 0.22)
        return (out / np.abs(out).max() * 0.22).astype(np.float32)
    return np.zeros(1, np.float32)


def add_sfx(audio, spec, scenes):
    for sc, spc in zip(scenes, spec["scenes"]):
        for e in spc.get("sfx", []):                     # [offset, kind] from scene start, or [line, offset, kind]
            at = sc["start"] + e[0] if len(e) == 2 else sc["steps"][e[0]] + e[1]
            a = _sfx(e[-1]); i = int(at * SR)
            if i >= 0 and i + len(a) < len(audio):
                audio[i:i + len(a)] += a
    return audio


def page_html(sid, scenes):
    tpl = (HERE / "templates" / f"{sid}.html").read_text(encoding="utf-8")
    eng = (HERE / "engine.js").read_text(encoding="utf-8")
    inject = f"<script>window.__TL={json.dumps({'scenes': scenes})};</script><script>{eng}</script>"
    tpl = tpl.replace('src="../../', f'src="{HERE.as_uri()}/')     # the page may lie in any folder, and the pictures must still load
    return tpl.replace("</body>", inject + "</body>")


def pictures_ready(pg):
    """Every picture is loaded and decoded. A missing one stops the video, or it would be a white box."""
    bad = pg.evaluate("""async () => { const bad = [];
        for (const m of document.images) { try { await m.decode(); } catch (e) { bad.push(m.src.slice(0, 200)); } }
        return bad; }""")
    if bad:
        raise SystemExit(f"[pfa] {len(bad)} pictures do not load, first: {bad[0]}")


def seek(pg, t):
    """Shows second t. A scene with a real screen film also loads the right picture of it."""
    return pg.evaluate("async t => { const r = window.seek(t); if (window.__film) await window.__film(); return r; }", float(t))


def prepare(sid, work):
    """The pictures of the screen film, if this video has one."""
    if (HERE / f"film/{sid}/log.json").exists() and not (HERE / f"film/{sid}/film.mp4").exists():
        raise SystemExit(f"[pfa] the screen film is missing: git add -f studio/film/{sid}/film.mp4")
    if (HERE / f"film/{sid}/film.mp4").exists():
        import film
        film.frames(sid, work)


STING = HERE / "assets" / "sting.mp4"


def insert_sting(src, out, at):
    """Put the branded sting into src at `at` seconds: cut, encode the three parts the same way, join (low memory)."""
    sd = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(STING)]).decode())
    tmp = Path(out).parent / ".sting_parts"
    tmp.mkdir(exist_ok=True)
    enc = ["-vf", "fps=25,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2"]
    parts = [(["-t", str(at), "-i", str(src)], "a.mp4"), (["-i", str(STING)], "b.mp4"), (["-ss", str(at), "-i", str(src)], "c.mp4")]
    for inp, name in parts:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-threads", "2", *inp, *enc, str(tmp / name)], check=True)
    (tmp / "list.txt").write_text("".join(f"file '{n}'\n" for _, n in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-c", "copy",
                    "-movflags", "+faststart", str(out)], check=True)
    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()
    return sd


def main():
    a = sys.argv[1:]
    if a and a[0] == "--insert-sting":                     # --insert-sting <in.mp4> <seconds> <out.mp4>
        print("[sting] inserted", insert_sting(a[1], a[3], float(a[2])), "s")
        return
    sid = a[0]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    fps = int(opt("--fps", 25))
    spec = load(sid)
    sys.path.insert(0, str(HERE))
    scenes, total, audio = timeline(spec, opt("--voice"), "--estimate" in a, "--fill" in a)
    work = HERE / "build" / sid
    work.mkdir(parents=True, exist_ok=True)
    (work / "page.html").write_text(page_html(sid, scenes), encoding="utf-8")
    prepare(sid, work)
    (work / "timeline.json").write_text(json.dumps({"total": total, "scenes": scenes}, indent=1))
    print(f"[pfa] {sid}: {total/60:.1f} min, {len(scenes)} scenes")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        warns = []
        pg.on("console", lambda m: warns.append(m.text) if m.type == "warning" else None)
        pg.goto((work / "page.html").as_uri())
        pictures_ready(pg)
        pg.wait_for_timeout(400)
        for w in warns:
            print("[pfa] WARN", w)
        holds = [(sc["start"], sc["end"]) for sc, spc in zip(scenes, spec["scenes"]) if spc.get("hold")]
        ev = [e for e in pg.evaluate("__events()") if not any(a0 <= e <= b0 for a0, b0 in holds)]
        still = [(round(x, 1), round(y - x, 1)) for x, y in zip(ev, ev[1:]) if y - x > MAX_STILL]
        if still:
            print(f"[pfa] screen still > {MAX_STILL:.0f} s at: " + ", ".join(f"{x}s ({d}s)" for x, d in still))
        if opt("--preview"):
            for ts in opt("--preview").split(","):
                seek(pg, ts)
                pg.screenshot(path=str(work / f"preview_{float(ts):07.2f}.png"))
            print("previews in", work)
            b.close()
            return
        wav = work / "audio.wav"
        if "--no-music" not in a:
            audio = add_music(audio)
        audio = np.clip(add_sfx(audio, spec, scenes), -0.98, 0.98).astype(np.float32)
        sf.write(wav, audio, SR)
        out = opt("--out", str(work / f"{sid}.mp4"))
        n = int(total * fps)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                               "-i", "-", "-i", str(wav), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                               "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out],
                              stdin=subprocess.PIPE)
        last, last_sig, shots = None, None, 0
        for i in range(n):
            r = seek(pg, i / fps)
            if r["anim"] or r["sig"] != last_sig or last is None:
                last = pg.screenshot(type="jpeg", quality=92)
                last_sig = r["sig"]
                shots += 1
            ff.stdin.write(last)
            if i % (fps * 30) == 0:
                print(f"  {i / fps / 60:.1f} min · {shots} screenshots", flush=True)
        ff.stdin.close()
        ff.wait()
        b.close()
    if "--sting" in a and STING.exists() and len(scenes) > 1:
        at = scenes[1]["start"]                              # after the opening hook scene
        tmp = Path(out).with_suffix(".nosting.mp4")
        Path(out).rename(tmp)
        sd = insert_sting(tmp, out, at)
        tmp.unlink()
        (work / "timeline.json").write_text(json.dumps({"total": total + sd, "scenes": scenes, "sting": {"at": at, "dur": sd}}, indent=1))
    print("[pfa] wrote", out)


if __name__ == "__main__":
    main()
