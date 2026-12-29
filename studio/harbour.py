"""Our own drawings for the lead form video: a harbour at night. Every boat is an enquiry, the lighthouse is the instant reply,
the little tug is the AI that gives each boat its colour, and the shop on the pier is asleep."""

HEAT = {"new": "#f4f7fb", "hot": "#f0453a", "warm": "#ff9f2e", "cold": "#4aa8ff"}


def boat(k=1.0, heat="new", cls=""):
    """A small sailing boat. JS may change the colour of .sail."""
    return f'''<svg class="boat {cls}" viewBox="-170 -300 340 380" width="{340 * k:.0f}" height="{380 * k:.0f}" style="position:absolute;left:{-170 * k:.0f}px;top:{-300 * k:.0f}px;overflow:visible">
<path d="M0 -286V-8" stroke="#5a371b" stroke-width="11" stroke-linecap="round"/><path class="sail" d="M10 -276Q120 -160 132 -40H10z" fill="{HEAT[heat]}"/><path class="sail" d="M-10 -240Q-84 -130 -92 -40H-10z" fill="{HEAT[heat]}" opacity=".82"/><path d="M10 -190Q80 -176 100 -132M10 -110Q90 -100 124 -80" stroke="#0002" stroke-width="5" fill="none"/>
<path class="pen" d="M0 -290L-52 -276L0 -262z" fill="#ffd43b"/><path d="M-150 -22H152Q138 52 96 62H-98Q-140 48 -150 -22z" fill="#8a4a24"/><path d="M-150 -22H152L148 0H-145z" fill="#f2e3c8"/><circle cx="-70" cy="26" r="10" fill="#2a1608"/><circle cx="-20" cy="26" r="10" fill="#2a1608"/><circle cx="30" cy="26" r="10" fill="#2a1608"/></svg>'''


def tug(k=1.0):
    """The AI: a tug boat with a face. JS: tugLife."""
    return f'''<svg class="tug" viewBox="-190 -230 380 320" width="{380 * k:.0f}" height="{320 * k:.0f}" style="position:absolute;left:{-190 * k:.0f}px;top:{-230 * k:.0f}px;overflow:visible">
<g class="puff" fill="#dfe8f4"><circle cx="-74" cy="-220" r="16"/><circle cx="-92" cy="-250" r="22"/><circle cx="-118" cy="-286" r="28"/></g><rect x="-94" y="-196" width="42" height="100" rx="6" fill="#ffd43b"/><rect x="-94" y="-176" width="42" height="18" fill="#22304a"/>
<rect x="-46" y="-168" width="140" height="130" rx="20" fill="#f4f7fb"/><rect x="-58" y="-184" width="164" height="26" rx="12" fill="#2f6fd6"/><rect x="-32" y="-146" width="112" height="60" rx="14" fill="#10253f"/><g class="eyes"><circle cx="2" cy="-116" r="13" fill="#22d3ff"/><circle cx="46" cy="-116" r="13" fill="#22d3ff"/></g><path d="M8 -66Q24 -52 40 -66" stroke="#10253f" stroke-width="6" fill="none" stroke-linecap="round"/>
<path d="M24 -184V-222" stroke="#8fa3bf" stroke-width="7"/><circle class="bulb" cx="24" cy="-226" r="11" fill="#58c17c"/><path d="M-168 -44H160Q150 44 104 62H-112Q-158 44 -168 -44z" fill="#2f6fd6"/><path d="M-168 -44H160L157 -20H-164z" fill="#ffd43b"/><text x="-6" y="34" text-anchor="middle" font-family="Inter" font-weight="900" font-size="50" fill="#fff">AI</text></svg>'''


def lighthouse(k=1.0):
    """Origin = the foot of the tower. The lamp is at (0, -640)."""
    bands = "".join(f'<path d="M{-92 + i * 9} {-i * 92}L{92 - i * 9} {-i * 92}L{92 - (i + 1) * 9} {-(i + 1) * 92}L{-92 + (i + 1) * 9} {-(i + 1) * 92}z" fill="{"#e2463c" if i % 2 == 0 else "#f7f3ea"}"/>' for i in range(6))
    return f'''<svg class="lh" viewBox="-260 -760 520 860" width="{520 * k:.0f}" height="{860 * k:.0f}" style="position:absolute;left:{-260 * k:.0f}px;top:{-760 * k:.0f}px;overflow:visible"><path d="M-250 96Q-226 8 -130 2H140Q230 14 252 96z" fill="#3b4760"/><path d="M-190 96Q-170 40 -104 34M120 40Q180 48 196 96" stroke="#2a3448" stroke-width="10" fill="none"/>
<defs><radialGradient id="lg"><stop offset=".2" stop-color="#fff3b8" stop-opacity=".9"/><stop offset="1" stop-color="#fff3b8" stop-opacity="0"/></radialGradient></defs><circle class="glow" cx="0" cy="-622" r="170" fill="url(#lg)"/>{bands}<rect x="-20" y="-64" width="40" height="64" rx="20" fill="#22304a"/><rect x="-14" y="-300" width="28" height="42" rx="14" fill="#22304a"/><rect x="-74" y="-572" width="148" height="22" rx="8" fill="#22304a"/><rect x="-44" y="-672" width="88" height="100" rx="10" fill="#ffe27a"/><path d="M-44 -640H44M-44 -606H44M-14 -672V-572M14 -672V-572" stroke="#22304a" stroke-width="5"/><path d="M-62 -672Q0 -750 62 -672z" fill="#e2463c"/><circle cx="0" cy="-722" r="11" fill="#ffd43b"/></svg>'''


def shop(k=1.0):
    """The shop on the pier: shutter down, CLOSED, a small lamp."""
    lines = "".join(f'<path d="M-112 {-96 + i * 15}H112" stroke="#6d7c93" stroke-width="4"/>' for i in range(7))
    stripes = "".join(f'<path d="M{-150 + i * 50} -166h50v30a25 22 0 0 1-50 0z" fill="{"#e2463c" if i % 2 == 0 else "#fff"}"/>' for i in range(6))
    return f'''<svg class="shp" viewBox="-190 -270 380 290" width="{380 * k:.0f}" height="{290 * k:.0f}" style="position:absolute;left:{-190 * k:.0f}px;top:{-270 * k:.0f}px;overflow:visible"><rect x="-140" y="-190" width="280" height="190" fill="#c98f5a"/><rect x="-116" y="-108" width="232" height="108" fill="#8d9db3"/>{lines}<path d="M-168 -190L0 -262L168 -190z" fill="#7a3b2a"/>{stripes}
<g class="sign"><rect x="-66" y="-84" width="132" height="50" rx="9" fill="#10253f"/><text x="0" y="-49" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#fff">CLOSED</text></g></svg>'''


def pier(w=1500):
    posts = "".join(f'<i style="position:absolute;left:{60 + i * 230}px;top:30px;width:30px;height:330px;background:#4a2c16"></i>' for i in range(w // 230))
    return f'<div style="position:absolute;width:{w}px;height:36px;border-radius:6px;background:repeating-linear-gradient(90deg,#8a5529 0 70px,#79481f 70px 76px)"></div>{posts}'


def sea():
    """Four rows of waves. JS moves .wv."""
    out = ""
    for i, (z, y, c, l) in enumerate(((-900, 96, "#12305e", "#2a5590"), (-420, 150, "#0f2a54", "#24508c"), (60, 226, "#0c2348", "#1f467e"), (420, 330, "#091b3a", "#1a3c70"))):
        crest = f"url(&quot;data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='260' height='46'%3E%3Cpath d='M0 26Q32 0 65 26T130 26T195 26T260 26V46H0z' fill='%23{c[1:]}'/%3E%3Cpath d='M0 26Q32 0 65 26T130 26T195 26T260 26' stroke='%23{l[1:]}' stroke-width='6' fill='none'/%3E%3C/svg%3E&quot;)"
        out += f'<div class="h10 wv" data-i="{i}" data-z="{z}" data-y="{y}"><div style="position:absolute;left:-3200px;top:-26px;width:6400px;height:46px;background:{crest} repeat-x"></div></div><div class="h10" style="transform:translate3d(-3200px,{y + 18}px,{z}px)"><div style="position:absolute;width:6400px;height:1500px;background:{c}"></div></div>'
    return out


def sky():
    stars = "".join(f'<i style="position:absolute;left:{(i * 173) % 1910}px;top:{(i * 89) % 560}px;width:{2 + i % 3}px;height:{2 + i % 3}px;border-radius:50%;background:#fff;opacity:{.35 + (i % 5) * .13}"></i>' for i in range(70))
    return f'''<div style="position:absolute;inset:0;background:linear-gradient(#060b1f,#122a5c 52%,#27508c 66%)">{stars}<i style="position:absolute;left:1130px;top:90px;width:120px;height:120px;border-radius:50%;background:#fff6d8;box-shadow:0 0 90px 20px #fff6d844"></i></div>
<div class="dawn" style="position:absolute;inset:0;opacity:0;background:radial-gradient(900px 560px at 62% 62%,#ffe08a,#ff9e5e 40%,#e8688055 75%),linear-gradient(#3d4f9a,#e98a86 60%)"></div>'''


HARCSS = """<style>.h10{position:absolute;transform-style:preserve-3d;font-family:Inter}
.msgc{position:absolute;transform:translate(-50%,0);background:#fdf3dc;color:#33230f;border-radius:14px;padding:16px 26px;font:700 38px/1.2 Inter;white-space:nowrap;box-shadow:0 14px 40px #0008}.msgc i{font:700 26px Inter;color:#8a5a24;display:block;font-style:normal;margin-bottom:4px}
.beam{position:absolute;left:0;top:0;width:0;height:0;transform-origin:0 0}.beam svg{position:absolute;left:0;top:-300px;overflow:visible}
.ui{position:absolute;border-radius:20px;background:#fff;color:#1b2a41;box-shadow:0 30px 80px #0008;font-family:Inter}.ui label{display:block;font:600 24px Inter;color:#51617a;margin:0 0 6px}.ui .in{height:56px;border-radius:10px;background:#eef2f7;padding:0 18px;font:600 28px/56px Inter,'Noto Sans Devanagari';margin-bottom:16px;white-space:nowrap;overflow:hidden}
.bub{position:absolute;border-radius:36px;background:#fff;color:#10253f;font:800 54px/1.25 'Noto Sans Devanagari',Inter;padding:30px 44px;box-shadow:0 30px 80px #000a;white-space:nowrap}.bub small{display:block;font:600 34px/1.3 Inter;color:#5a6b85;margin-top:8px}.bub.j{background:#10253f;color:#fff;box-shadow:0 0 0 5px #58c17c,0 30px 80px #000a}.bub.j small{color:#a9bdd8}
.hi{font-family:'Noto Sans Devanagari',Inter}</style>"""

HARJS = r"""
const HC={new:[244,247,251],hot:[240,69,58],warm:[255,159,46],cold:[74,168,255]};
const mix=(a,b,u)=>`rgb(${a.map((x,i)=>Math.round(x+(b[i]-x)*u)).join()})`;
function sail(b,heat,u){b.querySelectorAll('.sail').forEach(s=>s.setAttribute('fill',mix(HC.new,HC[heat],u)));}
function bob(t,ph){return [Math.sin(t*1.5+ph)*9,Math.sin(t*1.15+ph*1.7)*3];}
function tugLife(el,t,busy){el.querySelectorAll('.tug').forEach(g=>{const b=t%3.1<.14;g.querySelector('.eyes').setAttribute('transform',`translate(${Math.sin(t*(busy?5:1.1))*(busy?9:5)} 0) `);g.querySelectorAll('.eyes circle').forEach(c=>c.setAttribute('r',b?3:13));g.querySelector('.bulb').setAttribute('fill',busy&&t*4%1<.5?'#ffd43b':'#58c17c');g.querySelectorAll('.puff circle').forEach((c,i)=>{const q=(t*.6+i/3)%1;c.setAttribute('cx',-73-q*70);c.setAttribute('cy',-206-q*110);c.setAttribute('r',10+q*24);c.setAttribute('opacity',(1-q)*.7);});});}
"""
