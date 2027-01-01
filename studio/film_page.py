"""Shared parts of a page that is built around a real screen film. Used with exec() after VID and NAMES are set (make_upi.py and later); make_phone_app.py is the older form.
Gives: scene, piece, path, hold, note, mono, ring, pop, pause, and finish(more_css) which writes templates/<VID>.html."""
import html
import json
import re
import subprocess
from pathlib import Path

import clips
import flow as flow_
from film import FILMCSS, FILMJS, Film

HERE = Path(__file__).resolve().parent
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, INTRO, LIVEJS = (NS[k] for k in ("CSS", "ch", "g", "INTRO", "LIVEJS"))
SPEC = json.loads((HERE / f"specs/{VID}.json").read_text(encoding="utf-8"))
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
SAY = {s["id"]: [val(x) for x in s["say"]] for s in SPEC["scenes"]}
F = Film(VID, SAY)
RED, GRN, YEL, CYA, INK = "#ff8f8f", "#58c17c", "#ffd43b", "#7ee7ff", "#13213a"
S = []

# ---- how long every line is spoken, so that the typing on the film fits to it
LEN = {}
for sid, i, v, text, key in clips.items(SPEC):
    f = HERE / f"voice/{VID}/{key}.opus"
    LEN[sid, i] = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)])) if f.exists() else len(text) * .07

at = F.at


def bar(on=0):
    return '<div class="way">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 < on else ""}"><b>{"✓" if i + 1 < on else i + 1}</b>{n}</span>' for i, n in enumerate(NAMES)) + "</div>"


def piece(sid, line, a, b, z=None, word=None, share=(0, .95), d=0.0, label=""):
    """Film from second a to b, spread over a share of the spoken line."""
    sec = LEN[sid, line] * (share[1] - share[0])
    r = max(.05, (b - a) / sec)
    return [(line, word, d + (0 if word else LEN[sid, line] * share[0]), a, b, r, z, *([label] if label else []))]


def path(sid, line, stops, share=(0, .95)):
    """One run through the film, with another part of the screen at some seconds: [second, part], ..., [last second]."""
    a, b, sec = stops[0][0], stops[-1][0], LEN[sid, line] * (share[1] - share[0])
    r = (b - a) / sec
    return [(line, None, LEN[sid, line] * share[0] + (t - a) / r, t, n[0], r, z) for (t, z), n in zip(stops, stops[1:])]


hold = lambda line, t, z=None, word=None, d=0.0: [(line, word, d, t, t, 1, z)]
scene = lambda sid, body, on=0: f'<section class="scene" data-scene="{sid}">{body}{bar(on)}</section>'
note = lambda y, t, a, c=YEL, x=1120, w=740, size=42: f'<div class="note" style="left:{x}px;top:{y}px;width:{w}px;box-sizing:border-box;border-color:{c};font-size:{size}px" {a}>{t}</div>'
mono = lambda t, c="#ffd43b": f'<span style="font-family:JB;color:{c};font-variant-ligatures:none">{html.escape(t)}</span>'
ring = lambda y, h, a, x=6, w=1068: f'<div class="ring" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}></div>'
beads = lambda y, name, nums, a, c=CYA, more="": f'<div class="beads" style="top:{y}px;border-color:{c}" {a}><em>{name}</em>{"".join(f"<b>{n}</b>" for n in nums) or "<i>empty</i>"}{more}</div>'
pop = lambda s, w=None, u=None, d=None: g(s, **({"w": w} if w else {}), fx="pop", **({"until": u} if u else {}), **({"d": d} if d is not None else {}))
pause = lambda t="Pause and type", more="": f'<div class="pause" style="{more}" data-live="pause"><svg viewBox="0 0 120 120" width="120" height="120"><circle cx="60" cy="60" r="50" fill="none" stroke="#ffffff30" stroke-width="12"/><circle class="arc" cx="60" cy="60" r="50" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round" stroke-dasharray="314" transform="rotate(-90 60 60)"/><rect x="42" y="38" width="12" height="44" rx="4" fill="{INK}"/><rect x="66" y="38" width="12" height="44" rx="4" fill="{INK}"/></svg><div>{t}<small>then press play</small></div></div>'


JS = FILMJS + r"""(function(){const cl=x=>Math.max(0,Math.min(1,x));
window.LIVE.pause=function(el,t,s){const n=s.steps.length-1,a=s.steps[n]+s.lens[n]-.25,b=s.dur-.15,u=cl((t-a)/.35),e=1-Math.pow(1-u,3);el.style.opacity=e;el.style.transform=`translateY(${(1-e)*40}px)`;el.querySelector('.arc').style.strokeDashoffset=314*cl((t-a)/(b-a));};})();"""
JS += flow_.JS
CSS2 = flow_.CSS + f"""{FILMCSS}<style>.film .fast{{top:auto;bottom:40px;right:auto;left:50%;transform:translateX(-50%);font-size:46px;padding:14px 34px}}
.way{{position:absolute;left:0;right:0;bottom:0;height:70px;background:#0b1a2d;border-top:2px solid #243a5e;display:flex;align-items:center;gap:12px;padding-left:36px;z-index:20}}.way span{{display:flex;align-items:center;gap:10px;font:700 25px Inter;color:#8fa3c0;padding:8px 20px 8px 10px;border-radius:99px;background:#16263f}}.way b{{width:34px;height:34px;border-radius:50%;background:#2c4268;color:#dbe6f5;display:grid;place-items:center;font-size:20px}}.way .on{{background:#ffd43b;color:#13213a}}.way .on b{{background:#13213a;color:#ffd43b}}.way .done{{color:#58c17c}}.way .done b{{background:#58c17c;color:#0c2a17}}
.note{{position:absolute;background:#10203aee;color:#fff;border-left:12px solid;border-radius:16px;padding:18px 30px;font:700 36px/1.35 Inter,'Noto Sans Devanagari';box-shadow:0 18px 50px #000a;z-index:6}}.ring{{position:absolute;border:6px solid #ffd43b;border-radius:14px;box-shadow:0 0 0 6px #ffd43b33;z-index:5}}
.pause{{position:absolute;right:60px;bottom:110px;display:flex;align-items:center;gap:26px;background:#ffd43b;color:{INK};border-radius:30px;padding:22px 44px 22px 26px;font:800 58px/1.1 'Inter Display',Inter;box-shadow:0 24px 70px #000b;opacity:0;z-index:12}}.pause small{{display:block;font:600 30px Inter;margin-top:6px;opacity:.75}}.pause circle:first-child{{stroke:#13213a30}}
.big19{{position:absolute;left:560px;top:250px;font:900 420px/1 'Inter Display',Inter;color:#ffd43b;text-shadow:0 20px 80px #000,0 0 30px #000;z-index:7}}.big19 small{{display:block;font:800 64px Inter;color:#fff;margin-top:-10px}}
.part{{position:absolute;top:290px;height:330px;border:5px solid;border-radius:30px;background:#142746;text-align:center;padding:26px 20px;box-sizing:border-box}}.part h3{{font:800 48px JB;margin-top:10px}}.part p{{font:600 33px Inter;color:#dbe6f5;margin-top:10px}}
.lockd{{position:absolute;left:330px;top:770px;width:1260px;box-sizing:border-box;display:flex;align-items:center;gap:34px;background:#3a1720;border:5px solid {RED};border-radius:28px;padding:24px 44px;font:800 45px/1.2 Inter}}.lockd span{{font-size:90px}}.lockd small{{display:block;font:600 36px Inter;color:#ffd7d7;margin-top:8px}}
.cmdl{{position:absolute;left:1000px;width:860px;box-sizing:border-box;background:#0b1424f2;border:3px solid #ffd43b;border-radius:18px;padding:18px 26px;font:700 38px JB;color:#fff;font-variant-ligatures:none;box-shadow:0 18px 50px #000a;z-index:6}}.cmdl b{{display:inline-grid;place-items:center;width:52px;height:52px;border-radius:50%;background:#ffd43b;color:{INK};font:800 30px Inter;margin-right:20px}}
.need{{position:absolute;left:380px;width:1160px;height:180px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:28px;display:flex;align-items:center;gap:40px;padding:0 44px;font:800 60px/1.15 Inter;z-index:6}}.need span{{font-size:90px}}.need small{{display:block;font:600 36px Inter;color:#b7c7de;margin-top:8px}}
.earc{{position:absolute;top:240px;width:880px;height:720px;box-sizing:border-box;border:5px solid;border-radius:30px;background:#142746;padding:34px 44px}}.earc h3{{font:800 52px Inter}}.earc .s{{font:600 32px Inter;color:#b7c7de;margin:6px 0 26px}}.q{{display:inline-block;background:#ffd43b;color:{INK};border-radius:18px;padding:14px 26px;font:700 42px 'Noto Sans Devanagari',Inter}}.earc .hd{{font:700 58px 'Noto Sans Devanagari';margin-top:34px}}.earc .ai{{margin-top:36px;background:#1f3a68;border-radius:20px;padding:22px 28px;font:600 40px/1.45 'Noto Sans Devanagari',Inter}}.earc .six{{margin-top:40px;font:900 130px 'Inter Display',Inter;color:{GRN}}}.earc .six small{{display:block;font:700 42px Inter;color:#dbe6f5}}
.what{{position:absolute;left:60px;top:70px;font:900 84px 'Inter Display',Inter;color:#fff;background:#d8433b;border-radius:24px;padding:12px 40px;z-index:7;box-shadow:0 20px 60px #000a}}
.whole{{position:absolute;inset:0 0 70px 0;background:#181818;display:flex;gap:30px;padding:26px 40px;font:500 28px/34.4px JB,'Noto Sans Devanagari';white-space:pre;font-variant-ligatures:none;z-index:4}}.whole .ln{{color:#6e7681;text-align:right;width:50px}}
.moon{{position:absolute;top:400px;width:580px;height:330px;box-sizing:border-box;border:5px solid;border-radius:26px;background:#142746;padding:26px 34px;font:600 44px/1.4 'Noto Sans Devanagari'}}.moon b{{display:block;font-size:64px;line-height:1.1}}
.tick{{position:absolute;left:60px;width:720px;box-sizing:border-box;background:#142746;border-radius:24px;padding:22px 34px;font:800 50px Inter}}.tick b{{color:{GRN};margin-right:24px}}
.chal{{position:absolute;left:840px;top:250px;width:1020px;height:630px;box-sizing:border-box;background:#0d1a2e;border:5px solid #ffd43b;border-radius:30px;padding:34px 44px}}.chal h3{{font:800 54px Inter;color:#ffd43b}}.chal p{{font:700 46px 'Noto Sans Devanagari',Inter;margin:18px 0 24px}}.chal pre{{font:600 35px/1.5 JB,'Noto Sans Devanagari';font-variant-ligatures:none;background:#181818;border-radius:18px;padding:20px 26px}}.chal pre i{{font:900 44px Inter;color:#ffd43b}}.chal small{{display:block;font:700 34px/1.35 JB;color:{CYA};margin-top:18px}}
.end1{{position:absolute;inset:0 0 70px 0;display:grid;place-content:center;text-align:center;font:900 82px/1.3 'Inter Display',Inter;padding:0 160px}}.end1 small{{display:block;font:700 48px Inter;color:#ffd43b;margin-top:30px}}
.road{{position:absolute;left:0;right:0;top:230px;display:flex;justify-content:center;align-items:center;gap:40px}}.stn{{width:660px;height:420px;box-sizing:border-box;border-radius:34px;background:#142746;border:6px solid #ffd43b;text-align:center;padding-top:40px}}.stn.ok{{border-color:{GRN}}}.stn b{{font-size:130px;line-height:1.1}}.stn.ok b{{color:{GRN}}}.stn h3{{font:800 54px Inter;margin-top:14px}}.stn p{{font:600 36px Inter;color:#dbe6f5;margin-top:12px}}
.off{{position:absolute;left:50%;top:18px;transform:translateX(-50%);background:#d8433b;color:#fff;font:900 40px Inter;border-radius:99px;padding:12px 36px;z-index:8;box-shadow:0 14px 40px #000a}}
.bug{{position:absolute;left:60px;width:1800px;height:130px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:24px;display:flex;align-items:center;gap:34px;padding:0 34px}}.bug b{{flex:none;width:64px;height:64px;border-radius:50%;background:#ffd43b;color:{INK};display:grid;place-items:center;font:800 38px Inter}}.bug code{{flex:none;width:760px;font:700 40px JB;color:{RED};font-variant-ligatures:none}}.bug p{{font:700 40px/1.25 Inter;color:#fff}}
.seven{{position:absolute;right:44px;bottom:30px;font:900 76px/1 'Inter Display',Inter;color:{GRN};text-align:right}}.seven small{{font:700 32px Inter!important;color:#dbe6f5!important}}
.beads,.diary{{position:absolute;left:1120px;width:740px;box-sizing:border-box;border:5px solid {CYA};border-radius:24px;background:#0d1a2e;padding:18px 26px;font:800 44px JB;color:#fff;z-index:6}}.beads{{display:flex;align-items:center;gap:16px;height:120px}}.beads em{{font:700 38px JB;color:#ffd43b;margin-right:10px}}.beads b{{background:#ffd43b;color:{INK};border-radius:16px;padding:8px 20px}}.beads i{{color:#8fa3c0;font:700 40px Inter}}
.diary{{border-color:#ffb35c;background:#3a2a14;height:200px;font-size:56px;text-align:center}}.diary em{{display:block;font:800 42px Inter;color:#ffb35c;margin-bottom:14px}}
.arrow{{position:absolute;left:1120px;width:740px;text-align:center;font:800 48px JB;color:#ffd43b;z-index:6}}.big25{{position:absolute;left:1120px;top:60px;font:900 380px/1 'Inter Display',Inter;color:#ffd43b;z-index:7}}.big25 small{{display:block;font:800 52px Inter;color:#fff;margin-top:6px}}
.film{{background:radial-gradient(700px 800px at 50% 45%,#1c3560,#0b1424)!important}}.need{{left:300px!important;width:1320px!important;font-size:52px!important}}.film .fast{{left:50%}}.whole{{right:auto!important;width:1080px;font-size:29px!important;line-height:36.5px!important;padding:40px 36px!important;box-sizing:border-box}}
.brand{{left:auto!important;right:36px;top:auto!important;bottom:9px;z-index:40}}</style>"""



def finish(more_css=""):
    for part_ in S:                                                # every cue word must really be spoken in its line
        k = re.search(r'data-scene="(\w+)"', part_)[1]
        for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
            s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
            if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in SAY[k][int(s)])):
                raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style>{CSS2}<style>{more_css}</style></head><body><div class="bgfx"></div>
    <div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:50px">Python for <i>AI</i></div>
    {"".join(S)}<script>{LIVEJS}{JS}</script></body></html>"""
    (HERE / "templates" / f"{VID}.html").write_text(page, encoding="utf-8")
    print("ok", len(page), "scenes", len(S))
