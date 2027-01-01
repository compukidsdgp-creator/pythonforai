"""The complete flow of a project as a moving map (check number 8 of the video standard).
  flow = Flow(say, nodes, edges)
  flow.map(scene, shows)        the map is drawn part by part:   shows = [(line, word or None, [node ids], [edge names]), ...]
  flow.run(scene, trips)        one real run travels through it, in 3D with the gliding camera: trips = [(line, word or None, edge name, what travels, what the next part shows[, what the sender shows]), ...]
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
.fhere span{width:128px;text-align:center;font:700 22px/1.1 Inter;color:#6f86a8}.fhere span i{display:block;font:normal 48px Inter;line-height:1.2;filter:grayscale(1);opacity:.45}.fhere span.on{color:#ffd43b}.fhere span.on i{filter:none;opacity:1}.fhere u{text-decoration:none;color:#35507d;font:800 30px Inter}
.f3{position:absolute;left:0;top:0;width:1920px;height:1010px;overflow:hidden;background:radial-gradient(1300px 800px at 50% 42%,#0f2450 0%,#060c19 72%)}.f3 .st{position:absolute;inset:0;perspective:1100px;perspective-origin:960px 430px}.f3 .w{position:absolute;left:960px;top:530px;width:0;height:0;transform-style:preserve-3d;will-change:transform}
.f3 .grid{position:absolute;left:-3400px;top:-2400px;width:6800px;height:4800px;transform:translate3d(0,230px,0) rotateX(90deg);background-image:linear-gradient(#3d7dff2e 2px,transparent 2px),linear-gradient(90deg,#3d7dff2e 2px,transparent 2px);background-size:160px 160px;-webkit-mask-image:radial-gradient(ellipse at 50% 50%,#000 35%,transparent 72%)}
.f3 .ways{position:absolute;left:-1680px;top:-1111px;width:3360px;height:2222px;transform:translate3d(0,228px,0) rotateX(90deg)}.f3 .ways svg{position:absolute;inset:0;overflow:visible}.f3 path{fill:none;stroke-linecap:round}.f3 .e0{stroke:#3d7dff88;stroke-width:12;stroke-dasharray:34 30}.f3 .e1{stroke:#ffd43b;stroke-width:16;opacity:0}
.f3 .stand{position:absolute}.f3 .fnode{background:linear-gradient(160deg,#1b3a70f5,#0c1a36fa);box-shadow:0 0 40px #4f8dff44,0 40px 90px #000a}
.f3 .orb{position:absolute;left:-30px;top:-30px;width:60px;height:60px;border-radius:50%;background:radial-gradient(circle,#fff 0%,#ffe680 30%,#ffb300 55%,transparent 72%);box-shadow:0 0 60px 22px #ffc83d88;opacity:0}.f3 .gh3{position:absolute;left:-17px;top:-17px;width:34px;height:34px;border-radius:50%;background:radial-gradient(circle,#ffd96acc,transparent 70%);opacity:0}
.f3 .vg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,transparent 58%,#000b 100%);z-index:6}.f3 .b1,.f3 .b2{position:absolute;left:0;right:0;background:#000;z-index:7}.f3 .b1{top:0}.f3 .b2{bottom:0}
.f3 .cap3{position:absolute;left:44px;bottom:20px;z-index:8;display:flex;gap:20px;align-items:center;font:800 38px/1.2 Inter;color:#fff;opacity:0}.f3 .cap3 b{font:800 30px JB;color:#13213a;background:#ffd43b;border-radius:10px;padding:5px 14px}</style>"""
JS = r"""(function(){const cl=x=>Math.max(0,Math.min(1,x)),io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},when=(k,s)=>s.steps[k.s]+s.lens[k.s]*k.f+k.d;
const paths=el=>el.__p||(el.__p=Object.fromEntries([...el.querySelectorAll('path.e1')].map(p=>[p.dataset.e,{p,b:el.querySelector(`path.e0[data-e="${p.dataset.e}"]`),n:p.getTotalLength()}])));
window.LIVE.flowmap=function(el,t,s){const D=el.__d||(el.__d=JSON.parse(el.dataset.k)),P=paths(el);
 for(const k of D){const a=when(k,s);k.n.forEach((id,i)=>{const u=cl((t-a-i*.25)/.45),q=1-Math.pow(1-u,3),n=el.querySelector(`[data-n="${id}"]`);n.style.opacity=u;n.style.transform=`scale(${.7+.3*q+.05*Math.sin(Math.PI*u)})`});
  k.e.forEach((e,i)=>{const u=io((t-a-.2-i*.3)/.7),{p,b,n}=P[e];for(const x of[p,b]){x.style.strokeDasharray=n;x.style.strokeDashoffset=n*(1-u);x.style.opacity=u>0?1:0}p.style.opacity=u>0&&u<1?1:Math.max(0,1-(t-a-.2-i*.3-.7)/.8)*(u>0)})}};
// the run in 3D, the look of the Person Detection video (owner, 1 Jan 2027): the camera glides from part to part behind a glowing packet
window.LIVE.flow3d=function(el,t,s){const sm=(a,b,x)=>cl((x-a)/(b-a)),D=el.__d||(el.__d=JSON.parse(el.dataset.k)),C=el.__c||(el.__c=Object.fromEntries(Object.entries(JSON.parse(el.dataset.c)).map(([k,v])=>[k,[(v[0]-960)*1.75,(v[1]-505)*2.2]]))),Q=x=>el.querySelector(x);
 const P=el.__q||(el.__q=Object.fromEntries([...el.querySelectorAll('path.e1')].map(p=>[p.dataset.e,{p,n:p.getTotalLength()}]))),K=D.map(k=>({...k,a:when(k,s)}));
 K.forEach((k,i)=>k.L=Math.max(.5,Math.min(1.7,(K[i+1]?K[i+1].a:1e9)-k.a-.15)));const Z=K[K.length-1],end=Z.a+Z.L+1.5,stop=s.end;
 // the camera: [time, x, z, distance, turn, tilt]
 const xs=Object.values(C).map(v=>v[0]),zs=Object.values(C).map(v=>v[1]),all=[(Math.min(...xs)+Math.max(...xs))/2,(Math.min(...zs)+Math.max(...zs))/2],far=[...all,Math.max(500,(Math.max(...xs)-Math.min(...xs)+900)*.64-880)];
 const ks=[[K[0].a-1.5,...far,-9,-27]];if(K[0].a-.05>ks[0][0])ks.push([K[0].a-.05,...C[K[0].from],190,13,-9]);
 K.forEach((k,i)=>{const f=C[k.from],g=C[k.to],side=(i%2?1:-1)*11,m=Math.hypot(g[0]-f[0],g[1]-f[1]);ks.push([k.a+k.L*.5,(f[0]+g[0])/2,(f[1]+g[1])/2,230+m*.1,side*.4,-11]);ks.push([k.a+k.L,g[0],g[1],170,side,-8]);const nx=K[i+1]?K[i+1].a:k.a+k.L+1.1;if(nx-k.a-k.L>.5)ks.push([nx-.1,g[0],g[1],60,side*.35,-6])});
 if(stop-end>.3)ks.push([Math.min(stop-.2,end+1.3),...far,8,-27]);
 let c=ks[0].slice(1);if(t>=ks[ks.length-1][0])c=ks[ks.length-1].slice(1);else for(let i=0;i<ks.length-1;i++)if(t>=ks[i][0]&&t<ks[i+1][0]){const u=(x=>x*x*(3-2*x))(cl((t-ks[i][0])/(ks[i+1][0]-ks[i][0])));c=ks[i].slice(1).map((v,j)=>v+(ks[i+1][j+1]-v)*u);break}
 const[x0,z0,d,yaw0,pit]=c,yaw=yaw0+Math.sin(t*.7)*1.2;Q('.w').style.transform=`translateZ(${-d}px) rotateX(${pit}deg) rotateY(${yaw}deg) translate3d(${-x0}px,0px,${-z0}px)`;
 const cy=Math.cos(yaw*Math.PI/180),sy=Math.sin(yaw*Math.PI/180),cp=Math.cos(pit*Math.PI/180),sp=Math.sin(pit*Math.PI/180),see=(x,y,z)=>{x-=x0;z-=z0;const a=x*cy+z*sy,b=-x*sy+z*cy,yy=y*cp-b*sp,zz=y*sp+b*cp-d,k=1100/Math.max(60,1100-zz);return[960+a*k,430+(yy+100)*k,zz]};
 const wide=sm(440,620,d);for(const id in C){const n=Q(`[data-n="${id}"]`),v=see(C[id][0],0,C[id][1]),o=1-sm(160,420,v[2]+d);n.parentNode.style.opacity=Math.max(wide,o);n.style.transform='scale(1.45)';n.style.boxShadow='';n.style.filter=`blur(${(Math.min(5,Math.max(0,Math.hypot(C[id][0]-x0,C[id][1]-z0)-560)/190)*(1-wide)).toFixed(2)}px)`;const g=n.querySelector('.got');if(g)g.style.opacity=0;n.querySelectorAll('div[data-r]').forEach(r=>{r.textContent=''})}
 for(const e in P)P[e].p.style.opacity=0;const at=tt=>{let r=null;for(const k of K)if(tt>=k.a&&tt<k.a+k.L){const u=io((tt-k.a)/k.L),{p,n}=P[k.e],q=p.getPointAtLength(n*u);r=[q.x-1680,-Math.sin(Math.PI*u)*170,q.y-1111+110,u,k]}return r};
 const pk=Q('.pk'),orb=Q('.orb'),now=at(t);pk.style.opacity=0;orb.style.opacity=0;if(now){const[x,y,z,u,k]=now;orb.style.opacity=1;orb.style.transform=`translate3d(${x}px,${y}px,${z}px)`;const v=see(x,y,z);pk.textContent=k.t;pk.style.opacity=k.t?cl((t-k.a)/.18)*cl((k.a+k.L-t)/.12+.15):0;const w=pk.offsetWidth/2+30;pk.style.transform=`translate(${Math.max(w,Math.min(1920-w,v[0]))}px,${Math.max(150,Math.min(820,v[1]-115))}px) translate(-50%,-50%)`}
 el.querySelectorAll('.gh3').forEach((g,i)=>{const q=at(t-(i+1)*.045);g.style.opacity=q&&now&&q[4]===now[4]?(.6-i*.08).toFixed(2):0;if(q)g.style.transform=`translate3d(${q[0]}px,${q[1]}px,${q[2]}px)`});
 const rows={};let ci=-1;K.forEach((k,i)=>{if(t<k.a)return;ci=i;if(k.c)el.querySelectorAll('.got').forEach(g=>{g.style.opacity=0});const u=io((t-k.a)/k.L),{p,n}=P[k.e],to=Q(`[data-n="${k.to}"]`),d=t-k.a-k.L;p.style.strokeDasharray=n;p.style.strokeDashoffset=n*(1-u);p.style.opacity=u>0?Math.max(.45,1-Math.max(0,d)/3):0;
  if(k.h){const g=Q(`[data-n="${k.from}"] .got`);g.textContent=k.h;g.style.opacity=1}
  if(d>=0){const b=Math.max(0,1-d/.7);to.style.transform=`scale(${1.45+.11*Math.sin(Math.PI*cl(d/.5))})`;if(!(K[i+1]&&t>K[i+1].a+.5))to.style.boxShadow=`0 0 0 ${8+10*b}px rgba(255,212,59,${.25+.45*b}),0 40px 90px #000a`;
   if(k.g){if(to.dataset.rows)(rows[k.to]=rows[k.to]||[]).push(k.g);else{const g=to.querySelector('.got');g.textContent=k.g;g.style.opacity=cl(d/.25)}}}});
 for(const id in rows){const r=[...Q(`[data-n="${id}"]`).querySelectorAll('div[data-r]')],x=rows[id].slice(-r.length);x.forEach((v,i)=>r[i].textContent=v)}
 const on=io(sm(.1,.9,t-(s.start||s.steps[0]-.5)));Q('.b1').style.height=86*on+'px';Q('.b2').style.height=92*on+'px';const cap=Q('.cap3');if(ci>=0){const k=K[ci],u=cl((t-k.a)/.35),h=id=>Q(`[data-n="${id}"] h3`).textContent;cap.querySelector('b').textContent=String(ci+1).padStart(2,'0');cap.querySelector('span').textContent=h(k.from)+'  →  '+h(k.to);cap.style.opacity=u;cap.style.transform=`translateX(${(1-u)*-30}px)`}else cap.style.opacity=0};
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

    def run(self, scene, trips, head="One real run, from the inside", fresh=""):
        """In 3D, the camera effect of pfa_person_alert: the owner wants it in every video (1 Jan 2027, 11:51 PM)."""
        k = [dict(self.cue(scene, s, w), e=e, t=t, g=g, **{"from": self.edges[e][0], "to": self.edges[e][1]}, h=(h or [""])[0], c=int(e == fresh)) for s, w, e, t, g, *h in trips]
        c = {i: n[:2] for i, n in self.nodes.items()}

        def way(n):
            a, b, bend = self.edges[n]
            (ax, ay), (bx, by) = [((x - 960) * 1.75 + 1680, (y - 505) * 2.2 + 1111) for x, y in (self.nodes[a][:2], self.nodes[b][:2])]
            d = math.hypot(bx - ax, by - ay)
            return f"M{ax:.0f} {ay:.0f}Q{(ax + bx) / 2 - (by - ay) / d * bend * 1.9:.0f} {(ay + by) / 2 + (bx - ax) / d * bend * 1.9:.0f} {bx:.0f} {by:.0f}"
        ways = "".join(f'<path class="{x}" data-e="{n}" d="{way(n)}"/>' for x in ("e0", "e1") for n in self.edges)
        cards = ""
        for i, n in self.nodes.items():
            x, y, ic, t, p, col = n[:6]
            h, rows = self.high(i), n[6] if len(n) > 6 else 0
            inner = (f"<em>{ic}</em><h3>{t}</h3>" + "".join(f'<div data-r="{r}"></div>' for r in range(rows))) if rows else f'<em>{ic}</em><h3>{t}</h3><p>{p}</p><span class="got"></span>'
            cards += f'<div class="stand" style="left:-500px;top:-400px;width:1000px;height:800px;transform:translate3d({(x - 960) * 1.75:.0f}px,0,{(y - 505) * 2.2:.0f}px)"><div class="fnode{" rows" if rows else ""}" data-n="{i}"{" data-rows=1" if rows else ""} style="left:{500 - self.w / 2:.0f}px;top:{400 - h / 2:.0f}px;width:{self.w}px;height:{h}px;border-color:{col}">{inner}</div></div>'
        return (f'<div class="f3" data-live="flow3d" data-c=\'{json.dumps(c)}\' data-k=\'{esc(json.dumps(k, ensure_ascii=False))}\'><div class="st"><div class="w"><div class="grid"></div><div class="ways"><svg width="3360" height="2222">{ways}</svg></div>{cards}'
                + "".join('<div class="gh3"></div>' for _ in range(7)) + f'<div class="orb"></div></div></div><div class="vg"></div><div class="b1"></div><div class="b2"></div><div class="pk"></div><div class="cap3"><b></b><span></span></div></div><div class="fhead" style="background:none">{head}</div>')

    def here(self, *on, sec=4.4, style=""):
        assert set(on) <= set(self.nodes)
        return f'<div class="fhere" data-live="flowhere" data-t="{sec}" style="{style}"><small>We are here</small>' + "<u>›</u>".join(f'<span class="{"on" if i in on else ""}"><i>{n[2]}</i>{n[3]}</span>' for i, n in self.nodes.items()) + "</div>"
