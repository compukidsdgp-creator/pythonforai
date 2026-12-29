"""Plays recorded pictures of the real program: cuts, typing, smooth zoom and a ring where something is clicked.
The pictures come from studio/record/<video>.py and lie in studio/screens/<video>/."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRCSS = """<style>.rsc{position:absolute;overflow:hidden;background:#fff;box-shadow:0 18px 50px #0009}.rsc .in{position:absolute;inset:0;overflow:hidden}.rsc .pl{position:absolute;left:0;top:0;transform-origin:0 0;will-change:transform}
.rsc .pl img{position:absolute;left:0;top:0;width:100%;height:100%;visibility:hidden}.rsc .tp{position:absolute;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;border:7px solid #ffb400;box-sizing:border-box;opacity:0;background:#ffd43b55}
.lap{border-radius:16px 16px 10px 10px;border:3px solid #35507c}.lap .bar{position:absolute;left:0;right:0;top:0;height:44px;background:#22385c;display:flex;align-items:center;gap:10px;padding:0 18px;z-index:3;font:600 23px JB;color:#cfe0f5}.lap .bar i{width:14px;height:14px;border-radius:50%;background:#ef6b5e}.lap .bar i+i{background:#f4bf4f}.lap .bar i+i+i{background:#61c554;margin-right:16px}.lap .in{top:44px}
.pho{border-radius:46px;border:13px solid #05080f}.pho .in{border-radius:32px}.pho .bar{display:none}</style>"""
SCRJS = r"""(function(){const cl=x=>Math.max(0,Math.min(1,x)),io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
window.LIVE.lscr=function(el,t,s){const K=el.__k||(el.__k=JSON.parse(el.dataset.k).map(k=>({...k,at:s.steps[Math.min(k.s,s.steps.length-1)]+(s.lens[Math.min(k.s,s.lens.length-1)]||0)*k.f+k.d})).sort((a,b)=>a.at-b.at));
 const W=+el.dataset.w,P=el.querySelector('.pl'),T=el.querySelector('.tp'),bw=el.clientWidth;let i=0,z=K[0].z;K.forEach((k,n)=>{if(t>=k.at)i=n;});
 el.querySelectorAll('img').forEach(m=>{const v=m.dataset.n===K[i].n?'visible':'hidden';if(m.style.visibility!==v)m.style.visibility=v;});
 for(let n=1;n<=i;n++)if(K[n].z){const u=io((t-K[n].at)/.9);z=z.map((a,j)=>a+(K[n].z[j]-a)*u);}
 const q=bw/z[2];P.style.transform=`scale(${q}) translate(${-z[0]}px,${-z[1]}px)`;
 let o=0;K.forEach(k=>{if(k.p){const u=(t-k.at+.55)/.9;if(u>0&&u<1){o=Math.sin(u*Math.PI);T.style.left=k.p[0]+'px';T.style.top=k.p[1]+'px';T.style.transform=`scale(${(1.5-.7*u)*Math.min(1.4,bw/W/q*1.1+.4)})`;}}});T.style.opacity=o;};})();"""


class Player:
    def __init__(self, video, say, sizes=None):
        self.video, self.say = video, say                      # say = {scene id: [spoken lines]}
        self.log = json.loads((HERE / f"screens/{video}/log.json").read_text(encoding="utf-8"))

    def show(self, scene, x, y, w, h, keys, a="", kind="lap", title="", wide=None):
        """keys = (line, spoken word or None, seconds later, picture, [x, y, width] of the part to show or None, [x, y] of a click or None)."""
        W, H = wide or ((390, 780) if kind == "pho" else (1280, 720))
        K, marks, names = [], "", []
        for s, word, d, n, z, p in keys:
            line = self.say[scene][s]
            assert not word or word in line, f"{scene} {s}: {word}"
            assert (HERE / f"screens/{self.video}/{n}.jpg").exists(), n
            K.append(dict(s=s, f=round(line.index(word) / len(line), 4) if word else 0, d=round(d, 2), n=n, z=z, p=p))
            marks += f'<i data-s="{s}" data-d="{round(d, 2)}"' + (f' data-w="{word}"' if word else "") + ' style="position:absolute"></i>'
            names += [n] if n not in names else []
        assert K[0]["z"], "the first picture needs a part to show"
        imgs = "".join(f'<img src="../../screens/{self.video}/{n}.jpg" data-n="{n}" alt="">' for n in names)
        return (f'<div class="rsc {kind}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><div class="bar"><i></i><i></i><i></i>{title}</div>'
                f'<div class="in" data-live="lscr" data-w="{W}" data-k=\'{json.dumps(K, ensure_ascii=False)}\'><div class="pl" style="width:{W}px;height:{H}px">{imgs}<div class="tp"></div></div></div>{marks}</div>')

    def typing(self, line, word, start, prefix, gap=.13):
        """All pictures of one typed field, one after the other."""
        fs = sorted(f.stem for f in (HERE / f"screens/{self.video}").glob(f"{prefix}[0-9][0-9].jpg"))
        assert fs, prefix
        return [(line, word, start + i * gap, n, None, None) for i, n in enumerate(fs)]
