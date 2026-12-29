"""World of the AI face-off: a sunny road trip in the mountains. Three jeeps = three apps, lamps on a sign = tests, toll gates = payments."""
CAR = {"A": "#ff9f2e", "B": "#3f8efc", "C": "#ff6fae"}


def jeep(who, k=1.0):
    """Origin = the ground under the middle. JS: jeepLife (wheels turn, body rocks)."""
    c = CAR[who]
    wheel = lambda x: f'<g transform="translate({x} -40)"><g class="wh"><circle r="40" fill="#1d2433"/><circle r="20" fill="#cdd6e4"/><path d="M-20 0H20M0 -20V20M-14 -14L14 14M14 -14L-14 14" stroke="#5d6a80" stroke-width="5"/></g></g>'
    return f'''<svg class="jeep" viewBox="-230 -300 460 310" width="{460 * k:.0f}" height="{310 * k:.0f}" style="position:absolute;left:{-230 * k:.0f}px;top:{-300 * k:.0f}px;overflow:visible"><ellipse cx="0" cy="2" rx="215" ry="13" fill="#0003"/><g class="body">
<rect x="-150" y="-276" width="196" height="34" rx="8" fill="#8a5a34"/><rect x="-128" y="-304" width="66" height="30" rx="7" fill="#e2463c"/><rect x="-52" y="-298" width="82" height="24" rx="7" fill="#2f8f6b"/><path d="M-164 -240H64L112 -150H-176z" fill="{c}"/><path d="M-148 -226H-52V-156H-158z" fill="#dff1ff"/><path d="M-38 -226H54L90 -156H-38z" fill="#dff1ff"/>
<circle cx="6" cy="-178" r="24" fill="#c98d5f"/><path d="M-18 -184Q-14 -208 8 -207Q30 -205 30 -182L22 -192Q4 -190 -18 -184z" fill="#2a1d16"/><circle cx="-100" cy="-178" r="22" fill="#a8703f"/><path d="M-122 -178Q-124 -204 -100 -203Q-76 -202 -78 -178Q-84 -194 -100 -193Q-116 -192 -122 -178z" fill="#3a2418"/>
<path d="M-206 -154H176Q206 -150 210 -118V-62H-206z" fill="{c}"/><path d="M-206 -84H210V-58H-206z" fill="#0002"/><circle cx="196" cy="-116" r="13" fill="#fff3b8"/><rect x="-216" y="-74" width="30" height="20" rx="6" fill="#33405a"/><rect x="186" y="-74" width="36" height="20" rx="6" fill="#33405a"/>
<circle cx="-14" cy="-106" r="40" fill="#fff"/><text x="-14" y="-84" text-anchor="middle" font-family="Inter" font-weight="900" font-size="62" fill="#1b2a41">{who}</text></g>{wheel(-122)}{wheel(124)}</svg>'''


def gate(n, k=1.0, c="#ffd43b"):
    """A toll gate = one payment. The bar has the class .bar."""
    return f'''<svg viewBox="-70 -330 330 340" width="{330 * k:.0f}" height="{340 * k:.0f}" style="position:absolute;left:{-70 * k:.0f}px;top:{-330 * k:.0f}px;overflow:visible"><rect x="-46" y="-190" width="92" height="190" rx="8" fill="#f7f3ea"/><rect x="-32" y="-172" width="64" height="54" rx="6" fill="#8fc7ea"/><path d="M-62 -190H62L44 -226H-44z" fill="#e2463c"/><rect x="-9" y="-262" width="18" height="40" fill="#5d6a80"/><circle cx="0" cy="-286" r="40" fill="{c}"/><text x="0" y="-266" text-anchor="middle" font-family="Inter" font-weight="900" font-size="56" fill="#10253f">{n}</text>
<g class="bar" transform="rotate(0 58 -96)"><rect x="50" y="-106" width="200" height="20" rx="10" fill="#fff"/><path d="M84 -106H116V-86H84zM150 -106H182V-86H150zM216 -106H242V-86H216z" fill="#e2463c"/></g><rect x="46" y="-112" width="24" height="112" rx="6" fill="#33405a"/></svg>'''


def sign(text, k=1.0, on=False):
    return f'''<svg viewBox="-170 -300 340 310" width="{340 * k:.0f}" height="{310 * k:.0f}" style="position:absolute;left:{-170 * k:.0f}px;top:{-300 * k:.0f}px;overflow:visible"><rect x="-12" y="-170" width="24" height="170" fill="#8a5a34"/><rect x="-164" y="-296" width="328" height="134" rx="18" fill="#1f7a4d" stroke="#fff" stroke-width="8"/><text x="0" y="-210" text-anchor="middle" font-family="Inter" font-weight="900" font-size="58" fill="#fff">{text}</text></svg>'''


def tree(k=1.0, c="#2f8f5b"):
    return f'<svg viewBox="-80 -230 160 235" width="{160 * k:.0f}" height="{235 * k:.0f}" style="position:absolute;left:{-80 * k:.0f}px;top:{-230 * k:.0f}px;overflow:visible"><rect x="-9" y="-50" width="18" height="52" fill="#7a4c2b"/><path d="M0 -226L58 -120H30L70 -44H-70L-30 -120H-58z" fill="{c}"/><path d="M0 -226L58 -120H30L70 -44H0z" fill="#0001"/></svg>'


def ridge(pts, c, snow=False):
    """One far mountain chain, drawn once and shifted slowly by JS (.rg)."""
    top = " ".join(f"L{i * 400} {y}" for i, y in enumerate(pts))
    caps = "".join(f'<path d="M{i * 400 - 74} {y + (pts[i - 1] - y) * .185:.0f}L{i * 400} {y}L{i * 400 + 74} {y + (pts[i + 1] - y) * .185:.0f}L{i * 400 + 30} {y + 46}L{i * 400} {y + 30}L{i * 400 - 34} {y + 50}z" fill="#fff"/>' for i, y in enumerate(pts) if snow and 0 < i < len(pts) - 1 and y < pts[i - 1] and y < pts[i + 1])
    return f'<svg width="{(len(pts) - 1) * 400}" height="700" style="position:absolute;left:0;top:0"><path d="M0 700{top}L{(len(pts) - 1) * 400} 700z" fill="{c}"/>{caps}</svg>'


def land():
    """Sky, sun, three mountain chains and the meadow. Everything far is flat: only .rg moves."""
    far, mid, near = [300, 120, 330, 60, 300, 150, 340, 90, 310, 130, 320], [400, 250, 420, 300, 440, 220, 410, 280, 430, 240, 420], [520, 430, 530, 450, 540, 420, 520, 460, 540, 430, 530]
    cloud = lambda x, y, k: f'<div class="cld" style="position:absolute;left:{x}px;top:{y}px;width:{260 * k:.0f}px;height:{70 * k:.0f}px;border-radius:60px;background:#fff;box-shadow:{60 * k:.0f}px {-34 * k:.0f}px 0 {8 * k:.0f}px #fff,{120 * k:.0f}px {-8 * k:.0f}px 0 #fff;opacity:.9"></div>'
    return f'''<div style="position:absolute;inset:0;overflow:hidden;background:linear-gradient(#58b4f0,#a9dcfb 46%,#fff0cf 62%)"><i style="position:absolute;left:1420px;top:80px;width:150px;height:150px;border-radius:50%;background:#ffe27a;box-shadow:0 0 120px 40px #ffe27a88"></i>{cloud(260, 170, .8)}{cloud(980, 110, .6)}
<div class="rg" data-sh=".03" style="position:absolute;top:120px">{ridge(far, "#8fb2d9", True)}</div><div class="rg" data-sh=".07" style="position:absolute;top:120px">{ridge(mid, "#5f93b8")}</div><div class="rg" data-sh=".14" style="position:absolute;top:60px">{ridge(near, "#4b9a78")}</div><div style="position:absolute;left:0;right:0;top:572px;bottom:0;background:linear-gradient(#7cc77e,#4f9f57)"></div></div>'''


LANES = {"A": (-330, 96), "B": (-20, 176), "C": (300, 262)}          # z and y of the three roads, far to near


def roads(x0=-3000, x1=9000):
    out = ""
    for w, (z, y) in LANES.items():
        for x in range(x0, x1, 3000):
            out += f'<div class="h3" style="transform:translate3d({x}px,{y}px,{z}px)"><div style="position:absolute;left:0;top:-46px;width:3002px;height:64px;background:#4a5468;border-top:7px solid #f2efe6;border-bottom:9px solid #39424f;box-sizing:border-box"></div><div style="position:absolute;left:0;top:-18px;width:3002px;height:7px;background:repeating-linear-gradient(90deg,#fff 0 70px,#0000 70px 150px)"></div></div>'
    return out


HILLCSS = """<style>.h3{position:absolute;transform-style:preserve-3d;font-family:Inter}
.tagb{position:absolute;transform:translate(-50%,0);background:#fff;color:#10253f;border-radius:16px;padding:12px 24px;font:900 44px/1.15 Inter;white-space:nowrap;box-shadow:0 12px 34px #0006}
.phone{position:relative;border-radius:44px;background:#0d1424;padding:12px;box-shadow:0 26px 60px #0009;box-sizing:border-box}.phone>div{border-radius:33px;overflow:hidden;position:relative;height:100%;background:#fff}.phone img{position:absolute;left:0;top:0;width:100%}</style>"""

HILLJS = r"""
function jeepLife(el,t,x){el.querySelectorAll('.wh').forEach(w=>w.setAttribute('transform',`rotate(${x/40*57.3})`));const b=el.querySelector('.body');b.setAttribute('transform',`translate(0 ${Math.sin(x*.05+t*3)*2.2}) rotate(${Math.sin(x*.021+t*1.7)*.7})`);}
function hills(el,cx,t){el.querySelectorAll('.rg').forEach(r=>{r.style.left=(-600-cx*(+r.dataset.sh))+'px';});el.querySelectorAll('.cld').forEach((c,i)=>{c.style.transform=`translateX(${t*(5+i*3)-cx*.015}px)`;});}
"""
