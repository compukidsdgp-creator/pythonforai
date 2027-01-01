"""The complete flow of a project as a moving map (check number 8 of the video standard).
  flow = Flow(say, nodes, edges)
  flow.map(scene, shows)        the map is drawn part by part:   shows = [(line, word or None, [node ids], [edge names]), ...]
  flow.run(scene, trips)        one real run travels through it: trips = [(line, word or None, edge name, what travels, what the next part shows[, what the sender shows]), ...]
                                fresh = the edge at which a new round starts: the old results go away
  flow.here(*node ids)          small map at the start of a step: here we are building now
nodes = {id: (x, y, icon, title, text, colour[, rows])}   centre in a field of 1920 x 1010; rows = so many things stay visible in this part (a list, a diary)
edges = {name: (from, to, bend)}                          bend: how far the line is curved, in points"""
import html
import json
import math
from itertools import count

W, H = 330, 190
CSS = """<style>.flow{position:absolute;left:0;top:0;width:1920px;height:1010px;overflow:hidden}.flow .stage{position:absolute;left:0;top:0;width:1920px;height:1010px;transform-origin:0 0;will-change:transform}
.flow svg{position:absolute;left:0;top:0;overflow:visible}.flow path{fill:none;stroke-linecap:round}.flow .e0{stroke:#35507d;stroke-width:9}.flow .e1{stroke:#ffd43b;stroke-width:11}
.fnode{position:absolute;box-sizing:border-box;background:#142746;border:6px solid;border-radius:30px;padding:14px 18px;text-align:center;box-shadow:0 20px 50px #0008}.fnode em{font:normal 62px Inter;line-height:1.05;display:block}.fnode h3{font:800 34px/1.15 Inter;color:#fff;margin-top:4px}.fnode p{font:600 27px/1.2 Inter;color:#c3d2e8;margin-top:4px}
.fnode.rows{text-align:left;padding:16px 22px}.fnode.rows em{display:inline;font-size:44px}.fnode.rows h3{display:inline;margin-left:12px;font-size:36px}.fnode.rows div{font:700 26px/38px JB;color:#ffe9a8;white-space:nowrap;overflow:hidden;font-variant-ligatures:none}
.fnode .got{position:absolute;left:50%;top:100%;transform:translate(-50%,10px);background:#fff;color:#13213a;border-radius:14px;padding:8px 18px;font:800 27px/1.2 Inter;white-space:nowrap;box-shadow:0 12px 30px #000a;opacity:0;z-index:5}
.pk{position:absolute;left:0;top:0;background:#ffd43b;color:#13213a;border-radius:99px;padding:12px 26px;font:800 31px/1.15 Inter;white-space:nowrap;box-shadow:0 0 0 10px #ffd43b44,0 0 60px #ffd43b;opacity:0;z-index:9}
.fhead{position:absolute;left:0;top:0;background:#0b1a2df2;border-radius:0 0 26px 0;padding:12px 40px 14px 44px;font:800 46px 'Inter Display',Inter;color:#fff;z-index:10}.fhead b{color:#ffd43b}
.fhere{position:absolute;left:30px;bottom:86px;width:1180px;height:150px;box-sizing:border-box;background:#0d1a2ef7;border:4px solid #ffd43b;border-radius:26px;display:flex;align-items:center;justify-content:center;gap:10px;z-index:11;opacity:0;box-shadow:0 24px 70px #000c}.fhere small{position:absolute;left:24px;top:-26px;background:#ffd43b;color:#13213a;border-radius:99px;padding:6px 22px;font:800 27px Inter}
.fhere span{width:128px;text-align:center;font:700 22px/1.1 Inter;color:#6f86a8}.fhere span i{display:block;font:normal 48px Inter;line-height:1.2;filter:grayscale(1);opacity:.45}.fhere span.on{color:#ffd43b}.fhere span.on i{filter:none;opacity:1}.fhere u{text-decoration:none;color:#35507d;font:800 30px Inter}</style>"""
JS = r"""(function(){const cl=x=>Math.max(0,Math.min(1,x)),io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},when=(k,s)=>s.steps[k.s]+s.lens[k.s]*k.f+k.d;
const paths=el=>el.__p||(el.__p=Object.fromEntries([...el.querySelectorAll('path.e1')].map(p=>[p.dataset.e,{p,b:el.querySelector(`path.e0[data-e="${p.dataset.e}"]`),n:p.getTotalLength()}])));
window.LIVE.flowmap=function(el,t,s){const D=el.__d||(el.__d=JSON.parse(el.dataset.k)),P=paths(el);
 for(const k of D){const a=when(k,s);k.n.forEach((id,i)=>{const u=cl((t-a-i*.25)/.45),q=1-Math.pow(1-u,3),n=el.querySelector(`[data-n="${id}"]`);n.style.opacity=u;n.style.transform=`scale(${.7+.3*q+.05*Math.sin(Math.PI*u)})`});
  k.e.forEach((e,i)=>{const u=io((t-a-.2-i*.3)/.7),{p,b,n}=P[e];for(const x of[p,b]){x.style.strokeDasharray=n;x.style.strokeDashoffset=n*(1-u);x.style.opacity=u>0?1:0}p.style.opacity=u>0&&u<1?1:Math.max(0,1-(t-a-.2-i*.3-.7)/.8)*(u>0)})}};
window.LIVE.flowrun=function(el,t,s){const D=el.__d||(el.__d=JSON.parse(el.dataset.k)),C=el.__c||(el.__c=JSON.parse(el.dataset.c)),P=paths(el),K=D.map(k=>({...k,a:when(k,s)}));K.forEach((k,i)=>{k.L=Math.max(.45,Math.min(1.15,(K[i+1]?K[i+1].a:1e9)-k.a-.12))});let pos=null,near=C[K[0].from];
 for(const e in P)P[e].p.style.opacity=0;const pk=el.querySelector('.pk');pk.style.opacity=0;el.querySelectorAll('.fnode').forEach(n=>{n.style.transform='';n.style.boxShadow='';const g=n.querySelector('.got');if(g)g.style.opacity=0;n.querySelectorAll('div[data-r]').forEach(r=>{r.textContent=''})});
 const rows={};let cam=[near[0],near[1]];
 K.forEach((k,i)=>{if(t<k.a)return;if(k.c)el.querySelectorAll('.got').forEach(g=>{g.style.opacity=0});const u=io((t-k.a)/k.L),{p,n}=P[k.e],to=el.querySelector(`[data-n="${k.to}"]`),d=t-k.a-k.L;p.style.strokeDasharray=n;p.style.strokeDashoffset=n*(1-u);p.style.opacity=Math.max(.35,1-Math.max(0,d)/3);
  const q=p.getPointAtLength(n*u);if(u<1){pk.textContent=k.t;pk.style.opacity=cl((t-k.a)/.15)*cl(-d/.12+.2);pos=q;pk.style.transform=`translate(${q.x}px,${q.y}px) translate(-50%,-50%)`}
  if(k.h){const g=el.querySelector(`[data-n="${k.from}"] .got`);g.textContent=k.h;g.style.opacity=1}
  if(d>=0){const b=Math.max(0,1-d/.7);to.style.transform=`scale(${1+.09*Math.sin(Math.PI*cl(d/.5))})`;to.style.boxShadow=`0 0 0 ${8+10*b}px rgba(255,212,59,${.25+.45*b}),0 20px 50px #0008`;if(K[i+1]&&t>K[i+1].a+.5)to.style.boxShadow='';
   if(k.g){if(to.dataset.rows)(rows[k.to]=rows[k.to]||[]).push(k.g);else{const g=to.querySelector('.got');g.textContent=k.g;g.style.opacity=cl(d/.25)}}}
  const f=C[k.from],g=C[k.to],m=[f[0]+(g[0]-f[0])*u,f[1]+(g[1]-f[1])*u],w=io((t-k.a)/.5);cam=[cam[0]+(m[0]-cam[0])*w,cam[1]+(m[1]-cam[1])*w]});
 for(const id in rows){const n=el.querySelector(`[data-n="${id}"]`),r=[...n.querySelectorAll('div[data-r]')],x=rows[id].slice(-r.length);x.forEach((v,i)=>r[i].textContent=v)}
 const first=K[0].a,last=K[K.length-1].a+1.15+.9,z=1+(+el.dataset.z-1)*io((t-first+.6)/1)*(1-io((t-last)/1)),hw=960/z,hh=505/z,x=Math.max(hw,Math.min(1920-hw,cam[0])),y=Math.max(hh,Math.min(1010-hh,cam[1]));
 el.querySelector('.stage').style.transform=`scale(${z}) translate(${hw-x}px,${hh-y}px)`};
window.LIVE.flowhere=function(el,t,s){const u=cl((t-.15)/.35)*(1-cl((t-(+el.dataset.t))/.4));el.style.opacity=u;el.style.transform=`translateY(${(1-u)*30}px)`};})();"""
esc = html.escape


MAPS = count()                                               # every map needs its own name for the arrow heads


class Flow:
    def __init__(self, say, nodes, edges, size=(W, H)):
        self.say, self.nodes, self.edges, (self.w, self.h) = say, nodes, edges, size

    def high(self, i):
        n = self.nodes[i]
        return self.h if len(n) < 7 else 84 + 38 * n[6]

    def border(self, i, tx, ty, gap=8):
        """Where a line from the centre of a part to tx, ty leaves the card."""
        x, y = self.nodes[i][:2]
        dx, dy = tx - x, ty - y
        k = min((self.w / 2 + gap) / abs(dx) if dx else 9e9, (self.high(i) / 2 + gap) / abs(dy) if dy else 9e9)
        return x + dx * k, y + dy * k

    def line(self, name):
        a, b, bend = self.edges[name]
        (ax, ay), (bx, by) = self.nodes[a][:2], self.nodes[b][:2]
        d = math.hypot(bx - ax, by - ay)
        cx, cy = (ax + bx) / 2 - (by - ay) / d * bend, (ay + by) / 2 + (bx - ax) / d * bend
        (x1, y1), (x2, y2) = self.border(a, cx, cy), self.border(b, cx, cy, 20)
        qx, qy = cx, cy
        return f"M{x1:.0f} {y1:.0f}Q{qx:.0f} {qy:.0f} {x2:.0f} {y2:.0f}"

    def body(self):
        m = f"fa{next(MAPS)}"
        svg = '<svg width="1920" height="1010"><defs><marker id="' + m + '" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4.2" markerHeight="4.2" orient="auto"><path d="M0 0L10 5L0 10z" style="fill:#35507d;stroke:none"/></marker></defs>'
        svg += "".join(f'<path class="e0" data-e="{n}" d="{self.line(n)}" marker-end="url(#{m})"/>' for n in self.edges) + "".join(f'<path class="e1" data-e="{n}" d="{self.line(n)}"/>' for n in self.edges) + "</svg>"
        out = ""
        for i, n in self.nodes.items():
            x, y, ic, t, p, c = n[:6]
            h, rows = self.high(i), n[6] if len(n) > 6 else 0
            inner = (f"<em>{ic}</em><h3>{t}</h3>" + "".join(f'<div data-r="{k}"></div>' for k in range(rows))) if rows else f'<em>{ic}</em><h3>{t}</h3><p>{p}</p><span class="got"></span>'
            out += f'<div class="fnode{" rows" if rows else ""}" data-n="{i}"{" data-rows=1" if rows else ""} style="left:{x - self.w / 2:.0f}px;top:{y - h / 2:.0f}px;width:{self.w}px;height:{h}px;border-color:{c}">{inner}</div>'
        return svg + out

    def cue(self, scene, s, word):
        line = self.say[scene][s]
        assert not word or word in line, f"{scene} {s}: {word}"
        return dict(s=s, f=round(line.index(word) / len(line), 4) if word else 0, d=0 if word else .1)

    def map(self, scene, shows, head="The complete flow"):
        k = [dict(self.cue(scene, s, w), n=n, e=e) for s, w, n, e in shows]
        assert {x for c in k for x in c["n"]} == set(self.nodes) and {x for c in k for x in c["e"]} == set(self.edges), "every part and every line must be shown"
        return f'<div class="fhead">{head}</div><div class="flow" data-live="flowmap" data-k=\'{esc(json.dumps(k, ensure_ascii=False))}\'><div class="stage">{self.body()}</div></div>'

    def run(self, scene, trips, zoom=1.35, head="One real run, from the inside", fresh=""):
        k = [dict(self.cue(scene, s, w), e=e, t=t, g=g, **{"from": self.edges[e][0], "to": self.edges[e][1]}, h=(h or [""])[0], c=int(e == fresh)) for s, w, e, t, g, *h in trips]
        c = {i: n[:2] for i, n in self.nodes.items()}
        return f'<div class="fhead">{head}</div><div class="flow" data-live="flowrun" data-z="{zoom}" data-c=\'{json.dumps(c)}\' data-k=\'{esc(json.dumps(k, ensure_ascii=False))}\'><div class="stage">{self.body()}<div class="pk"></div></div></div>'

    def here(self, *on, sec=4.4, style=""):
        assert set(on) <= set(self.nodes)
        return f'<div class="fhere" data-live="flowhere" data-t="{sec}" style="{style}"><small>We are here</small>' + "<u>›</u>".join(f'<span class="{"on" if i in on else ""}"><i>{n[2]}</i>{n[3]}</span>' for i, n in self.nodes.items()) + "</div>"
