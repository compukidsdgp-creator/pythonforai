"""Plays pieces of a real screen film inside a scene: normal speed while something is typed or spoken, faster while the computer works, with smooth zoom.
The film comes from studio/record/film_<video>.py and lies in studio/film/<video>/film.mp4 with log.json."""
import json
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
FPS = 15
FILMCSS = """<style>.film{position:absolute;overflow:hidden;background:#181818}.film canvas{position:absolute;left:0;top:0;transform-origin:0 0;will-change:transform}
.film .fast{position:absolute;right:26px;top:22px;background:#ffd43b;color:#10253f;font:800 34px Inter;border-radius:14px;padding:10px 22px;opacity:0;z-index:4}.film .finger{position:absolute;width:110px;height:110px;margin:-55px 0 0 -55px;border-radius:50%;border:8px solid #ffd43b;background:#ffd43b55;opacity:0;z-index:3}</style>"""
FILMJS = r"""(function(){const cl=x=>Math.max(0,Math.min(1,x)),io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
window.LIVE.film=function(el,t,s){const K=el.__k||(el.__k=JSON.parse(el.dataset.k).map(k=>({...k,at:s.steps[Math.min(k.s,s.steps.length-1)]+(s.lens[Math.min(k.s,s.lens.length-1)]||0)*k.f+k.d})).sort((a,b)=>a.at-b.at));
 let i=0,z=K[0].z;K.forEach((k,n)=>{if(t>=k.at)i=n;});
 for(let n=1;n<=i;n++)if(K[n].z){const u=io((t-K[n].at)/.9);z=z.map((a,j)=>a+(K[n].z[j]-a)*u);}
 const k=K[i],ft=Math.min(k.b,k.a+Math.max(0,t-k.at)*k.r),q=el.clientWidth/z[2],c=el.querySelector('canvas');c.style.transform=`scale(${q}) translate(${-z[0]}px,${-z[1]}px)`;
 const F=el.querySelector('.fast'),on=k.l&&ft<k.b;F.style.opacity=on?1:0;if(on)F.textContent='⏩ '+k.l;
 const G=el.querySelector('.finger');if(G){const T=el.__p||(el.__p=JSON.parse(el.dataset.p)),L=.5*Math.max(1,k.r),h=T.find(p=>ft>=p[0]-.12*L&&ft<p[0]+L);if(h&&k.r){const u=cl((ft-h[0]+.12*L)/(1.12*L));G.style.left=(h[1]-z[0])*q+'px';G.style.top=(h[2]-z[1])*q+'px';G.style.opacity=u<.7?1:(1-u)/.3;G.style.transform=`scale(${.75+.45*u})`;}else G.style.opacity=0;}
 el.__f=Math.max(1,Math.floor(ft*15)+1);};
window.__film=async()=>{for(const el of document.querySelectorAll('.film')){if(el.offsetParent===null||!el.__f||el.__f===el.__d)continue;const c=el.querySelector('canvas'),m=new Image();m.src='film/'+String(el.__f).padStart(6,'0')+'.jpg';await m.decode();c.getContext('2d').drawImage(m,0,0,c.width,c.height);el.__d=el.__f;}};})();"""


def frames(video, folder):
    """All pictures of the film, 15 for each second. Made once."""
    src, out = HERE / f"film/{video}/film.mp4", Path(folder) / "film"
    stamp, now = out / "made.txt", f"{src.stat().st_size}"
    if stamp.exists() and stamp.read_text() == now:
        return
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.jpg"):
        f.unlink()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vf", f"fps={FPS}", "-q:v", "3", str(out / "%06d.jpg")], check=True)
    stamp.write_text(now)


def sound(video, sr=48000):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", str(HERE / f"film/{video}/film.mp4"), "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"])
    return np.frombuffer(raw, np.float32).copy()


def beep(a, sr=48000):
    """The second in the film at which the 1000 Hz beep starts: the zero of log.json."""
    n = int(.02 * sr)
    t = np.arange(n) / sr
    w = np.exp(-2j * np.pi * 1000 * t)
    for i in range(0, min(len(a), 40 * sr) - n, n):
        b = a[i:i + n]
        e = np.sqrt(np.mean(b ** 2))
        if e > .02 and abs(np.dot(b, w)) / n * 2 / (e * 1.42) > .85:
            return i / sr
    raise SystemExit("no beep in the film")


class Film:
    def __init__(self, video, say):
        self.video, self.say = video, say
        self.log = json.loads((HERE / f"film/{video}/log.json").read_text(encoding="utf-8"))
        if "zero" not in self.log:                             # the beep at the start of the film sets the clock of the log
            self.log["zero"] = round(beep(sound(video)), 2)
            (HERE / f"film/{video}/log.json").write_text(json.dumps(self.log, ensure_ascii=False, indent=1), encoding="utf-8")
        self.zero, (self.w, self.h) = self.log["zero"], self.log.get("size", [1920, 1080])
        self.last = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(HERE / f"film/{video}/film.mp4")])) - .3   # nothing moves after it
        self.taps = [[round(self.zero + t, 2), x, y] for t, x, y in self.log.get("taps", [])]

    def at(self, name, n=0):
        """Film second of an event of the log."""
        return min(self.zero + [e["t"] for e in self.log["events"] if e["name"] == name][n], self.last)

    def show(self, scene, x, y, w, h, keys, a="", more=""):
        """keys = (line, spoken word or None, seconds later, from film second, to film second, speed, [x, y, width] of the part or None, optional label such as "9 seconds")."""
        K, marks = [], ""
        for s, word, d, fa, fb, r, z, *lab in keys:
            line = self.say[scene][s]
            assert not word or word in line, f"{scene} {s}: {word}"
            fa, fb = min(fa, self.last), min(fb, self.last)
            assert fb >= fa, (scene, s, fa, fb)
            K.append(dict(s=s, f=round(line.index(word) / len(line), 4) if word else 0, d=round(d, 2), a=round(fa, 2), b=round(fb, 2), r=round(r, 3), z=z, l=lab[0] if lab else ""))
            marks += f'<i data-s="{s}" data-d="{round(d, 2)}"' + (f' data-w="{word}"' if word else "") + ' style="position:absolute"></i>'
        assert K[0]["z"], "the first piece needs a part to show"
        near = [p for p in self.taps if any(k["r"] and k["a"] - 1 <= p[0] <= k["b"] + 1 for k in K)]
        taps = f" data-p='{json.dumps(near)}'" if self.taps else ""
        return f'<div class="film" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{more}" {a} data-live="film" data-k=\'{json.dumps(K, ensure_ascii=False)}\'{taps}><canvas width="{self.w}" height="{self.h}" style="width:{self.w}px;height:{self.h}px"></canvas>{'<div class="finger"></div>' if self.taps else ""}<div class="fast"></div>{marks}</div>'
