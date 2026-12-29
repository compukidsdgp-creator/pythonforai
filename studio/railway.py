"""Our own drawings for the mini CRM video: a small model railway. Every train is an open order, every coach is a card of a customer,
the signal is the next step, and the last station is SOLD."""

COL = {"blue": ("#2f6fd6", "#1f4fa0"), "red": ("#d9453b", "#a32c25"), "green": ("#2f9e63", "#1f7046"), "purple": ("#8a5bd0", "#63409b"), "orange": ("#ee8a2c", "#b8621a"), "teal": ("#1f9aa8", "#13707b")}


def wheel(x, y, r):
    return f'<g class="wh" data-x="{x}" data-y="{y}"><circle cx="{x}" cy="{y}" r="{r}" fill="#22304a"/><circle cx="{x}" cy="{y}" r="{r * .62:.0f}" fill="#c9d3e0"/><path d="M{x - r * .6:.0f} {y}H{x + r * .6:.0f}M{x} {y - r * .6:.0f}V{y + r * .6:.0f}" stroke="#22304a" stroke-width="5"/></g>'


def engine(k=1.0, col="red"):
    """A small steam engine, it drives to the right. Origin = on the rail, in the middle."""
    a, b = COL[col]
    return f'''<svg class="eng" viewBox="-190 -270 400 280" width="{400 * k:.0f}" height="{280 * k:.0f}" style="position:absolute;left:{-190 * k:.0f}px;top:{-270 * k:.0f}px;overflow:visible"><g class="smk" fill="#f4f7fb"><circle cx="106" cy="-250" r="14"/><circle cx="90" cy="-280" r="20"/><circle cx="66" cy="-316" r="26"/></g>
<rect x="-176" y="-206" width="150" height="160" rx="12" fill="{a}"/><path d="M-192 -206H-10L-24 -232H-178z" fill="{b}"/><rect x="-150" y="-184" width="98" height="66" rx="10" fill="#bfe6ff"/><path d="M-100 -184V-118" stroke="{b}" stroke-width="7"/><rect x="-40" y="-146" width="212" height="100" rx="46" fill="{a}"/><rect x="0" y="-146" width="14" height="100" fill="#ffd43b"/><rect x="76" y="-146" width="14" height="100" fill="#ffd43b"/><path d="M90 -140L84 -206H130L124 -140z" fill="#22304a"/><rect x="78" y="-218" width="58" height="16" rx="6" fill="#22304a"/><path d="M26 -144q0 -34 24 -34t24 34z" fill="#ffd43b"/>
<circle cx="172" cy="-98" r="17" fill="#fff3b8" stroke="#22304a" stroke-width="6"/><path d="M-184 -52H186L204 -14H150L136 -34H-184z" fill="{b}"/>{wheel(-128, -32, 32)}{wheel(-52, -32, 32)}{wheel(40, -24, 24)}{wheel(108, -24, 24)}</svg>'''


def coach(k=1.0, col="blue", name="", sub="", cls=""):
    """A coach with a name board. Origin = on the rail, in the middle."""
    a, b = COL[col]
    win = "".join(f'<rect x="{x}" y="-172" width="54" height="44" rx="8" fill="#ffeeb0"/>' for x in (-148, -80, -12, 56, 106)[:4])
    return f'''<svg class="cch {cls}" viewBox="-190 -210 380 220" width="{380 * k:.0f}" height="{220 * k:.0f}" style="position:absolute;left:{-190 * k:.0f}px;top:{-210 * k:.0f}px;overflow:visible"><path d="M-198 -40H-168M168 -40H198" stroke="#22304a" stroke-width="12" stroke-linecap="round"/><path d="M-176 -186Q-170 -208 -150 -208H150Q170 -208 176 -186z" fill="{b}"/><rect x="-172" y="-188" width="344" height="148" rx="12" fill="{a}"/>{win}<rect x="124" y="-172" width="34" height="126" rx="6" fill="{b}"/>
<rect x="-154" y="-118" width="266" height="68" rx="9" fill="#fff"/><text x="-21" y="-90" text-anchor="middle" font-family="Inter" font-weight="800" font-size="{30 if len(name) < 14 else 25}" fill="#10253f">{name}</text><text x="-21" y="-62" text-anchor="middle" font-family="Inter" font-weight="600" font-size="{21 if len(sub) < 19 else 19}" fill="#51617a">{sub}</text><rect x="-172" y="-48" width="344" height="14" rx="5" fill="#22304a"/>{wheel(-112, -24, 24)}{wheel(112, -24, 24)}</svg>'''


def signal(k=1.0, cls="sg"):
    """JS: .lr is the red lamp, .lg the green one, .arm moves."""
    return f'''<svg class="{cls}" viewBox="-80 -430 160 440" width="{160 * k:.0f}" height="{440 * k:.0f}" style="position:absolute;left:{-80 * k:.0f}px;top:{-430 * k:.0f}px;overflow:visible"><rect x="-7" y="-300" width="14" height="300" fill="#c9d3e0"/><rect x="-34" y="-12" width="68" height="14" rx="5" fill="#55657f"/><circle class="hr" cx="0" cy="-376" r="66" fill="#ff4b3e" opacity=".32"/><circle class="hg" cx="0" cy="-318" r="66" fill="#45e08a" opacity="0"/><rect x="-32" y="-420" width="64" height="146" rx="30" fill="#17253d" stroke="#c9d3e0" stroke-width="6"/><circle class="lr" cx="0" cy="-380" r="20" fill="#ff4b3e"/><circle class="lg" cx="0" cy="-316" r="20" fill="#1f4a3a"/></svg>'''


def station(name, k=1.0, wide=430):
    """A platform with a yellow name board, as on an Indian station."""
    w = wide
    return f'''<svg class="stn" viewBox="{-w / 2 - 40} -390 {w + 80} 400" width="{(w + 80) * k:.0f}" height="{400 * k:.0f}" style="position:absolute;left:{(-w / 2 - 40) * k:.0f}px;top:{-390 * k:.0f}px;overflow:visible"><rect x="{-w / 2 - 30}" y="-34" width="{w + 60}" height="44" rx="4" fill="#8d99ac"/><rect x="{-w / 2 - 30}" y="-40" width="{w + 60}" height="12" rx="4" fill="#ffd43b"/><rect x="{-w / 2 + 20}" y="-214" width="{w - 40}" height="176" fill="#f2e3c8"/><path d="M{-w / 2 - 14} -210H{w / 2 + 14}L{w / 2 - 34} -280H{-w / 2 + 34}z" fill="#b5533c"/><rect x="-36" y="-138" width="72" height="100" rx="6" fill="#7a4a2a"/><rect x="{-w / 2 + 50}" y="-150" width="66" height="60" rx="6" fill="#ffeeb0"/><rect x="{w / 2 - 116}" y="-150" width="66" height="60" rx="6" fill="#ffeeb0"/>
<path d="M{-w * .3} -240V-388M{w * .3} -240V-388" stroke="#55657f" stroke-width="10"/><rect x="{-w / 2 + 10}" y="-386" width="{w - 20}" height="86" rx="10" fill="#ffd43b" stroke="#22304a" stroke-width="7"/><text x="0" y="-326" text-anchor="middle" font-family="Inter" font-weight="900" font-size="{50 if len(name) < 12 else 42}" fill="#10253f">{name}</text></svg>'''


def tree(k=1.0, c="#2f7d4f"):
    return f'<svg viewBox="-70 -190 140 200" width="{140 * k:.0f}" height="{200 * k:.0f}" style="position:absolute;left:{-70 * k:.0f}px;top:{-190 * k:.0f}px;overflow:visible"><rect x="-9" y="-60" width="18" height="62" fill="#6b4426"/><circle cx="0" cy="-116" r="58" fill="{c}"/><circle cx="-34" cy="-84" r="38" fill="{c}"/><circle cx="36" cy="-86" r="40" fill="{c}"/><circle cx="-16" cy="-134" r="20" fill="#fff" opacity=".12"/></svg>'


def rails(w=7600):
    """Two rails on wooden sleepers. The top of the rail is y = 0."""
    return f'<div style="position:absolute;left:{-w // 2}px;top:-1px;width:{w}px;height:9px;background:#dfe6ef;border-radius:3px"></div><div style="position:absolute;left:{-w // 2}px;top:8px;width:{w}px;height:20px;background:repeating-linear-gradient(90deg,#6b4426 0 34px,transparent 34px 76px)"></div><div style="position:absolute;left:{-w // 2}px;top:26px;width:{w}px;height:16px;background:#a89a86"></div>'


def land():
    """The table of the model railway: far hills, fields, three tracks."""
    hill = lambda x, y, z, w, h, c: f'<div class="h12" style="transform:translate3d({x}px,{y}px,{z}px)"><div style="position:absolute;left:{-w // 2}px;top:{-h}px;width:{w}px;height:{h * 2}px;border-radius:50%;background:{c}"></div></div>'
    out = "".join(hill(-2600 + i * 1150, 330, -1500, 1800 + i % 3 * 300, 560 + i % 2 * 180, ("#4f8f6a", "#5b9c74", "#468460")[i % 3]) for i in range(6))
    for z, c in ((-1200, "#5fa66f"), (-620, "#6cb277"), (-60, "#78bd7e"), (420, "#6cb277")):
        out += f'<div class="h12" style="transform:translate3d(0,{160}px,{z}px)"><div style="position:absolute;left:-4200px;top:0;width:8400px;height:1500px;background:{c}"></div></div>'
    out += "".join(f'<div class="h12" style="transform:translate3d({x}px,166px,{z}px)">{tree(k, c)}</div>' for x, z, k, c in ((-1900, -1100, 1.3, "#2f7d4f"), (-1500, -900, 1.1, "#3a8d58"), (-700, -1100, 1.5, "#2f7d4f"), (150, -950, 1.2, "#3a8d58"), (820, -1100, 1.4, "#2f7d4f"), (1500, -900, 1.2, "#3a8d58"), (2200, -1000, 1.5, "#2f7d4f"), (2900, -950, 1.2, "#3a8d58"), (-2500, -950, 1.4, "#2f7d4f")))
    return out


def sky():
    stars = "".join(f'<i style="position:absolute;left:{(i * 173) % 1910}px;top:{(i * 89) % 460}px;width:{2 + i % 3}px;height:{2 + i % 3}px;border-radius:50%;background:#fff;opacity:{.35 + (i % 5) * .13}"></i>' for i in range(60))
    cloud = lambda x, y, s: f'<i class="cld" data-x="{x}" style="position:absolute;top:{y}px;width:{240 * s:.0f}px;height:{60 * s:.0f}px;border-radius:60px;background:#fff;opacity:.85;box-shadow:{50 * s:.0f}px {-26 * s:.0f}px 0 {6 * s:.0f}px #fff"></i>'
    return f'''<div style="position:absolute;inset:0;background:linear-gradient(#5db4ee,#bfe4f8 55%,#fdf0cf 72%)"><i style="position:absolute;left:1500px;top:90px;width:130px;height:130px;border-radius:50%;background:#fff3b0;box-shadow:0 0 90px 30px #fff3b088"></i>{cloud(200, 120, 1)}{cloud(900, 70, .8)}{cloud(1500, 210, 1.1)}</div><div class="ngt" style="position:absolute;inset:0;opacity:0;background:linear-gradient(#070d24,#16305f 60%,#31598f)">{stars}<i style="position:absolute;left:1500px;top:90px;width:110px;height:110px;border-radius:50%;background:#fff6d8;box-shadow:0 0 70px 14px #fff6d844"></i></div>'''


RAILCSS = """<style>.h12{position:absolute;transform-style:preserve-3d;font-family:Inter}
.note{position:absolute;transform:translate(-50%,0);background:#fff;color:#10253f;border-radius:16px;padding:16px 28px;font:800 40px/1.2 Inter;white-space:nowrap;box-shadow:0 14px 40px #0008}.note small{display:block;font:600 27px Inter;color:#51617a}
.ui{position:absolute;border-radius:20px;background:#fff;color:#1b2a41;box-shadow:0 30px 80px #0008;font-family:Inter}.ui label{display:block;font:600 24px Inter;color:#51617a;margin:0 0 6px}.ui .in{height:58px;border-radius:10px;background:#eef2f7;padding:0 18px;font:600 28px/58px Inter;white-space:nowrap;overflow:hidden}
.bub{position:absolute;border-radius:36px;background:#fff;color:#10253f;font:800 54px/1.25 Inter;padding:30px 44px;box-shadow:0 30px 80px #000a;white-space:nowrap}.bub small{display:block;font:600 34px/1.3 Inter;color:#5a6b85;margin-top:8px}</style>"""

RAILJS = r"""
function lamp(e,go){e.querySelectorAll('.lr').forEach(x=>x.setAttribute('fill',go>.5?'#5a1f1c':'#ff4b3e'));e.querySelectorAll('.lg').forEach(x=>x.setAttribute('fill',go>.5?'#45e08a':'#1f4a3a'));e.querySelectorAll('.hr').forEach(x=>x.setAttribute('opacity',.34*(1-go)));e.querySelectorAll('.hg').forEach(x=>x.setAttribute('opacity',.4*go));}
function roll(e,x,k){e.querySelectorAll('.wh').forEach(w=>w.setAttribute('transform',`rotate(${x/(28*(k||1))*57.3} ${w.dataset.x} ${w.dataset.y})`));}
function smoke(e,t,on){e.querySelectorAll('.smk circle').forEach((c,i)=>{const q=(t*(on>.1?.9:.25)+i/3)%1;c.setAttribute('cx',106-q*(on>.1?120:26));c.setAttribute('cy',-236-q*100);c.setAttribute('r',10+q*24);c.setAttribute('opacity',(1-q)*(.25+.6*on));});}
"""
