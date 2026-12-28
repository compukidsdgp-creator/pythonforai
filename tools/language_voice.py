"""The English or Bengali audio track of a finished video, timed to the Hindi video.
    python3 tools/language_voice.py <id> en|bn [out.mp3]
Script: studio/english|bengali/<id>.json = {scene id: [one line for each Hindi line]}. Each line starts when its Hindi line starts, so the
same pictures fit. Lines are saved by their text in studio/english|bengali/<id>/, so only a changed line is recorded again.
English: Kokoro am_michael (Apache 2.0), recorded here; its files come from GitHub releases into ~/.cache/kokoro (330 MB).
Bengali: Indic Parler "Arjun", recorded by voice.yml with language=bn and saved by voice-fetch.yml."""
import hashlib, json, subprocess, sys, urllib.request
from pathlib import Path

ROOT, VOICE, FOLDER = Path(__file__).resolve().parents[1], {"en": "am_michael", "bn": "arjun"}, {"en": "english", "bn": "bengali"}
key = lambda lang, text: hashlib.sha1(f"{VOICE[lang]}\n{text.strip()}".encode()).hexdigest()[:12]
SLOW, FAST, OVER = .92, 1.14, .4            # allowed speeds, and seconds a line may run into the pause after it


def main(sid, lang, out=None):
    import numpy as np, soundfile as sf
    sys.path.insert(0, str(ROOT / "studio")); import render as R
    spec, script = R.load(sid), json.loads((ROOT / f"studio/{FOLDER[lang]}/{sid}.json").read_text(encoding="utf-8"))
    scenes, total, _ = R.timeline(spec); folder = ROOT / "studio" / FOLDER[lang] / sid; folder.mkdir(exist_ok=True); model = None

    def say(text, speed):
        nonlocal model
        if model is None:
            from kokoro_onnx import Kokoro
            c = Path.home() / ".cache/kokoro"; c.mkdir(parents=True, exist_ok=True)
            for n in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
                if not (c / n).exists(): urllib.request.urlretrieve("https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/" + n, c / (n + ".part")); (c / (n + ".part")).rename(c / n)
            model = Kokoro(str(c / "kokoro-v1.0.onnx"), str(c / "voices-v1.0.bin"))
        a, sr = model.create(text, voice=VOICE["en"], speed=speed, lang="en-us"); return R.trim(R.resample(a.astype(np.float32), sr))

    track, long = np.zeros(int(total * R.SR) + R.SR, np.float32), []
    for sc, spc in zip(scenes, spec["scenes"]):
        lines = script.get(sc["id"], [])
        if len(lines) != len(spc["say"]): sys.exit(f"{sc['id']}: {len(spc['say'])} Hindi lines but {len(lines)} {FOLDER[lang]} lines")
        for i, (at, room, text) in enumerate(zip(sc["steps"], sc["lens"], lines), 1):
            f = folder / f"{key(lang, text)}.opus"
            if f.exists(): a = R.trim(R._decode(f)[0])
            elif lang == "bn": sys.exit(f"{sc['id']} line {i} is not recorded yet: run voice.yml with language=bn, then voice-fetch.yml")
            else:
                a = say(text, 1.0); d = len(a) / R.SR
                if d > room + .3 or d < room * .86: a = say(text, min(FAST, max(SLOW, d / room)))
                w = f.with_suffix(".wav"); sf.write(w, a, R.SR); subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(w), "-c:a", "libopus", "-b:a", "64k", str(f)], check=True); w.unlink()
            d = len(a) / R.SR
            if lang == "bn" and (d > room + .3 or d < room * .86):      # these lines come at one speed: fit them here, within the same limits
                r = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(R.SR), "-ac", "1", "-i", "-", "-af", f"atempo={min(FAST, max(SLOW, d / room)):.3f}", "-f", "f32le", "-"], input=a.astype(np.float32).tobytes(), capture_output=True, check=True); a = np.frombuffer(r.stdout, np.float32)
            if len(a) / R.SR > room + OVER: long.append(f"{sc['id']} line {i}: {len(a) / R.SR:.1f} s in {room:.1f} s")
            k = int(at * R.SR); track[k:k + len(a)] += a / max(1e-6, np.abs(a).max()) * .89
    if long: sys.exit("too long, shorten these lines:\n" + "\n".join(long))
    used = {key(lang, t) for L in script.values() for t in L}
    for f in folder.glob("*.opus"):
        if f.stem not in used: f.unlink()
    out = Path(out or ROOT / f"studio/build/{sid}/{FOLDER[lang]}.mp3"); out.parent.mkdir(parents=True, exist_ok=True); wav = out.with_suffix(".wav")
    sf.write(wav, np.clip(R.add_sfx(R.add_music(track), spec, scenes), -.98, .98).astype(np.float32), R.SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-b:a", "160k", str(out)], check=True); wav.unlink(); print("wrote", out, f"{total:.0f} s, {len(used)} lines")


if __name__ == "__main__": main(*sys.argv[1:4])
