"""Our own underwater world: an octopus that changes its colour, a reef, bubbles and a small yellow submarine. All drawn here, moved by SEAJS."""


def octo(cls="", scale=1, color="#b9a6d6"):
    """The skin is currentColor, so one line of script camouflages it. The arms are drawn by the script."""
    arms = "".join(f'<g class="arm8" data-i="{i}"><path class="s1" fill="none" stroke="currentColor" stroke-width="{40 - abs(i - 3.5) * 2:.0f}" stroke-linecap="round"/><path class="s3" fill="none" stroke="#0003" stroke-width="{40 - abs(i - 3.5) * 2:.0f}" stroke-linecap="round" opacity="{.75 if i % 2 else 0}"/><path class="s2" fill="none" stroke="#fff8" stroke-width="13" stroke-linecap="round" stroke-dasharray="0 27"/></g>' for i in (1, 3, 5, 0, 7, 2, 4, 6))
    spots = "".join(f'<circle cx="{a}" cy="{b}" r="{r}"/>' for a, b, r in ((-90, -230, 26), (-30, -290, 20), (50, -270, 30), (105, -200, 18), (-120, -150, 18), (10, -200, 22), (80, -130, 14), (-50, -150, 13), (-5, -335, 12)))
    eye = lambda x: f'<g transform="translate({x} -48)"><ellipse rx="50" ry="46" fill="currentColor"/><ellipse rx="50" ry="46" fill="#0002"/><ellipse class="ball8" rx="37" ry="34" fill="#ffe9a8"/><rect class="pup8" x="-27" y="-8" width="54" height="16" rx="8" fill="#141021"/><circle cx="-13" cy="-14" r="7" fill="#fff"/></g>'
    return f'<svg class="octo8 {cls}" viewBox="-520 -400 1040 900" style="position:absolute;left:{-520 * scale}px;top:{-400 * scale}px;width:{1040 * scale}px;height:{900 * scale}px;color:{color};overflow:visible">{arms}<path d="M-112 10C-190-90-190-370 0-372S190-90 112 10C80 62-80 62-112 10z" fill="currentColor"/><path d="M-112 10C-190-90-190-370 0-372-120-330-130-110-60 44z" fill="#fff2"/><g class="spot8" fill="#0002">{spots}</g>{eye(-82)}{eye(82)}</svg>'


def sub(k=1):
    return f'<svg class="sub8" viewBox="-330 -230 660 420" style="position:absolute;left:{-330 * k}px;top:{-230 * k}px;width:{660 * k}px;height:{420 * k}px;overflow:visible"><defs><linearGradient id="sb1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset=".55" stop-color="#ffc21f"/><stop offset="1" stop-color="#c98500"/></linearGradient></defs><path d="M-60-104h120l-16-66h-76z" fill="#e8a400"/><path d="M10-168v-46h54" stroke="#e8a400" stroke-width="15" fill="none" stroke-linecap="round"/><g class="prop8"><ellipse cx="258" cy="-46" rx="15" ry="48" fill="#dbe6f5"/><ellipse cx="258" cy="46" rx="15" ry="48" fill="#dbe6f5"/></g><path d="M190-40h66v80h-66z" fill="#c98500"/><path d="M180-20l74-96h26l-26 116 26 116h-26L180 20z" fill="#e8a400"/><rect x="-262" y="-108" width="478" height="216" rx="108" fill="url(#sb1)"/><path d="M-250 40q230 74 450 0" stroke="#a86f00" stroke-width="7" fill="none" opacity=".6"/>' + "".join(f'<circle cx="{x}" cy="-8" r="46" fill="#dbe6f5"/><circle cx="{x}" cy="-8" r="34" fill="#0d3b57"/><path d="M{x - 20}-24q14-16 34-8" stroke="#bfe6ff" stroke-width="7" fill="none" stroke-linecap="round"/>' for x in (-142, -18, 106)) + '<circle cx="-256" cy="6" r="24" fill="#fff8d8"/></svg>'


def coral(color, k=1, seed=0):
    """A branching coral as strokes."""
    out = []
    def grow(x, y, a, n, w):
        import math
        L = 38 + (seed * 13 + n * 17 + int(abs(x))) % 30
        x2, y2 = x + L * math.sin(a), y - L * math.cos(a); out.append(f'<path d="M{x:.0f} {y:.0f}L{x2:.0f} {y2:.0f}" stroke-width="{w}"/>')
        if n: [grow(x2, y2, a + d, n - 1, max(9, w - 6)) for d in (-.42 - (seed % 3) * .06, .36 + (n % 2) * .12)]
    for a in (-.35, .05, .42): grow(0, 0, a, 3, 32)
    return f'<svg viewBox="-260 -330 520 340" style="position:absolute;left:{-260 * k}px;top:{-330 * k}px;width:{520 * k}px;height:{340 * k}px;overflow:visible" stroke="{color}" stroke-linecap="round" fill="none">{"".join(out)}</svg>'


def weed(color, h=700, k=1, seed=0):
    return f'<svg class="weed8" data-i="{seed}" viewBox="-60 -{h} 120 {h}" style="position:absolute;left:{-60 * k}px;top:{-h * k}px;width:{120 * k}px;height:{h * k}px;overflow:visible;transform-origin:50% 100%"><path d="M0 0' + "".join(f'q{38 if i % 2 else -38} {-h / 16:.0f} 0 {-h / 8:.0f}' for i in range(8)) + f'" stroke="{color}" stroke-width="30" fill="none" stroke-linecap="round"/></svg>'


bubbles = lambda n, w=5000, h=2600, d=2600: "".join(f'<i class="bb8" data-i="{i}" style="position:absolute;left:{(i * 733) % w - w // 2}px;top:{(i * 401) % h - h // 2}px;width:{8 + (i * 7) % 22}px;height:{8 + (i * 7) % 22}px;border-radius:50%;background:radial-gradient(circle at 32% 30%,#fff,#bfe6ff55 45%,#bfe6ff22);transform:translateZ({(i * 577) % d - d // 2}px)"></i>' for i in range(n))

SEAJS = """
const seaLife=(el,t)=>{
 el.querySelectorAll('.octo8').forEach(o=>{const m=+(o.dataset.move||1);o.querySelectorAll('.arm8').forEach(g=>{const i=+g.dataset.i,u=i-3.5,s=Math.sin(t*1.3+i*1.7)*m,c=Math.cos(t*1.05+i*2.3)*m,x0=u*26,x1=u*70+s*14,y1=120+c*10,x2=u*105+s*46,y2=250+(3.5-Math.abs(u))*26+c*26,x3=u*118+(u<0?-1:1)*(70+c*38),y3=330+(3.5-Math.abs(u))*22+s*34;const d=`M${x0} 20C${x1} ${y1} ${x2} ${y2} ${x3} ${y3}`;g.querySelectorAll('path').forEach(p=>p.setAttribute('d',d));});
  const b=(t%4.3)>4.15?.15:1;o.querySelectorAll('.ball8,.pup8').forEach(e=>e.setAttribute('transform',`scale(1 ${b})`));});
 el.querySelectorAll('.prop8').forEach(p=>p.setAttribute('transform',`translate(0 0) scale(1 ${Math.cos(t*22)})`));
 el.querySelectorAll('.weed8').forEach(w=>{const i=+w.dataset.i;w.style.transform=`rotate(${Math.sin(t*.8+i)*5}deg) skewX(${Math.sin(t*.6+i*2)*5}deg)`;});
 el.querySelectorAll('.bb8').forEach(b=>{const i=+b.dataset.i;b.style.marginTop=-((t*(50+i*13%70)+i*90)%2600-1300)+'px';b.style.marginLeft=Math.sin(t*1.4+i)*22+'px';});
};
const mixc=(a,b,u)=>{const p=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),A=p(a),B=p(b);return `rgb(${A.map((v,i)=>Math.round(v+(B[i]-v)*u)).join(',')})`;};
"""
