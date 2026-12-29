"""Our own drawings for the Jarvis control video: a kathputli puppet stage inside a laptop. Jarvis is a ring of light above it, and the puppets hang on his strings."""
import math

HAND = '<circle cx="{x}" cy="{y}" r="13" fill="#e8b48a"/>'
KEYS = "".join(f'<rect x="{-52 + (i % 4) * 28}" y="{-28 + (i // 4) * 26}" width="21" height="19" rx="5" fill="{"#ffd43b" if i == 11 else "#dbe8ff"}"/>' for i in range(12))
BODY = {
    "app": ('<rect x="-68" y="-108" width="136" height="164" rx="18" fill="#2f6fd6"/><rect x="-54" y="-94" width="108" height="48" rx="8" fill="#0c1a30"/><text class="num" x="44" y="-60" text-anchor="end" font-family="JB" font-weight="800" font-size="34" fill="#7ee7ff">42</text>' + KEYS, "#1c4a99", "#ff7a3d", "#c94a12"),
    "file": ('<path d="M-68 -108H34L68 -74V56H-68z" fill="#fff"/><path d="M34 -108V-74H68z" fill="#c9d6ea"/>' + "".join(f'<rect x="-50" y="{-72 + i * 24}" width="{(70, 100, 84, 100, 58)[i]}" height="10" rx="5" fill="#9db3d8"/>' for i in range(5)) + '<rect x="4" y="20" width="58" height="28" rx="7" fill="#e5342b"/><text x="33" y="41" text-anchor="middle" font-family="Inter" font-weight="900" font-size="19" fill="#fff">PDF</text>', "#9db3d8", "#e23c6b", "#9c1c43"),
    "song": ('<rect x="-76" y="-100" width="152" height="150" rx="26" fill="#f0a92e"/><circle class="spk" cx="-32" cy="-14" r="30" fill="#5a3208"/><circle cx="-32" cy="-14" r="12" fill="#ffd98a"/><circle class="spk" cx="36" cy="-14" r="30" fill="#5a3208"/><circle cx="36" cy="-14" r="12" fill="#ffd98a"/><rect x="-54" y="-86" width="108" height="28" rx="9" fill="#5a3208"/><path d="M-44 -72H44" stroke="#ffd98a" stroke-width="5" stroke-dasharray="6 7"/>', "#b97512", "#2bb38a", "#12735a"),
}


def puppet(kind, k=1.0, cls=""):
    """A string puppet: turban, face, and an app, a file or a radio as its body."""
    body, dark, cloth, cloth2 = BODY[kind]
    face = {"app": '<path d="M-20 -140Q0 -128 20 -140" stroke="#5a2a12" stroke-width="5" fill="none" stroke-linecap="round"/>',
            "file": '<path d="M-28 -143Q-14 -154 0 -144Q14 -154 28 -143Q14 -134 0 -140Q-14 -134 -28 -143z" fill="#2a1608"/>',
            "song": '<ellipse cx="0" cy="-140" rx="11" ry="8" fill="#8c1f2f"/><circle cx="-47" cy="-146" r="7" fill="#ffd43b"/><circle cx="47" cy="-146" r="7" fill="#ffd43b"/>'}[kind]
    skirt = "".join(f'<path d="M{-66 + i * 22} 50h22l{(i - 2.5) * 5 + 4:.0f} 62h-30z" fill="{cloth if i % 2 else cloth2}"/>' for i in range(6))
    return f'''<svg class="pup {cls}" viewBox="-170 -270 340 420" width="{340 * k:.0f}" height="{420 * k:.0f}" style="position:absolute;left:{-170 * k:.0f}px;top:{-270 * k:.0f}px;overflow:visible">
<g class="armL"><path d="M-66 -78L-118 -128" stroke="{dark}" stroke-width="22" stroke-linecap="round"/>{HAND.format(x=-124, y=-134)}</g><g class="armR"><path d="M66 -78L118 -128" stroke="{dark}" stroke-width="22" stroke-linecap="round"/>{HAND.format(x=124, y=-134)}</g>
{skirt}<rect x="-14" y="-122" width="28" height="22" fill="#d59a6c"/>{body}
<circle cx="0" cy="-162" r="46" fill="#e8b48a"/><circle cx="-16" cy="-166" r="6" fill="#2a1608"/><circle cx="16" cy="-166" r="6" fill="#2a1608"/>{face}
<path d="M-54 -182Q-58 -236 0 -238T54 -182Q0 -204 -54 -182z" fill="{cloth}"/><path d="M-50 -196Q0 -226 52 -192" stroke="{cloth2}" stroke-width="9" fill="none"/><path d="M-30 -222Q4 -230 42 -214" stroke="{cloth2}" stroke-width="7" fill="none"/><circle cx="0" cy="-206" r="9" fill="#ffd43b"/><path d="M0 -238Q-14 -262 6 -270Q16 -254 6 -238z" fill="{cloth2}"/></svg>'''


def bin_(k=1.0):
    """The bin: no strings, lid closed, a cobweb. Nobody can move it."""
    return f'''<svg viewBox="-120 -170 240 240" width="{240 * k:.0f}" height="{240 * k:.0f}" style="position:absolute;left:{-120 * k:.0f}px;top:{-170 * k:.0f}px;overflow:visible"><path d="M-70 -104H70L58 60H-58z" fill="#6b7c93"/>{"".join(f'<path d="M{x} -84L{x * .82:.0f} 42" stroke="#4a5a70" stroke-width="9" stroke-linecap="round"/>' for x in (-36, 0, 36))}<rect x="-84" y="-124" width="168" height="24" rx="10" fill="#8d9db3"/><rect x="-24" y="-142" width="48" height="20" rx="9" fill="none" stroke="#8d9db3" stroke-width="9"/><path d="M70 -100L118 -100M70 -100L108 -62M70 -100L74 -52M92 -100Q92 -84 86 -80M104 -100Q106 -76 92 -66" stroke="#dfe8f4" stroke-width="2.5" fill="none" opacity=".8"/></svg>'''


def ring(k=1.0):
    """The ring of light, the face of Jarvis. JS: ringLife(el, t, state, power)."""
    lines = "".join(f'<line x1="0" y1="-118" x2="0" y2="-140" transform="rotate({i * 7.5})"/>' for i in range(48))
    return f'<svg class="rng" viewBox="-200 -200 400 400" width="{400 * k:.0f}" height="{400 * k:.0f}" style="position:absolute;left:{-200 * k:.0f}px;top:{-200 * k:.0f}px;overflow:visible"><circle class="gl" r="180" fill="url(#rg)" opacity=".5"/><defs><radialGradient id="rg"><stop offset=".45" stop-color="#22d3ff" stop-opacity=".5"/><stop offset="1" stop-color="#22d3ff" stop-opacity="0"/></radialGradient></defs><g stroke-width="7" stroke-linecap="round" stroke="#22d3ff">{lines}</g><circle class="in" r="92" fill="#0f1d36" stroke="#22d3ff" stroke-width="5"/><text class="rt" y="10" text-anchor="middle" font-family="Inter" font-weight="800" font-size="27" fill="#fff">Jarvis</text></svg>'


def curtain(side, w=1000, h=1120):
    c = "repeating-linear-gradient(90deg,#7c1022 0 26px,#a81a33 26px 52px,#c62845 52px 66px,#a81a33 66px 92px)"
    return f'<div class="cur {side}" style="position:absolute;top:0;{side}:0;width:{w}px;height:{h}px;background:{c};transform-origin:{side} 0;box-shadow:0 0 60px #000a"><div style="position:absolute;left:0;right:0;bottom:0;height:46px;background:repeating-linear-gradient(90deg,#ffd43b 0 10px,#d9a41c 10px 20px)"></div></div>'


def theatre(w=2000, h=1120):
    """The laptop: its screen is the stage. Origin = the middle of the stage opening. .cur.left and .cur.right move in JS."""
    folds = "".join(f'<path d="M{i * w / 10:.0f} 0h{w / 10:.0f}v56a{w / 20:.0f} 58 0 0 1-{w / 10:.0f} 0z" fill="{"#c62845" if i % 2 else "#a81a33"}"/>' for i in range(10))
    stars = "".join(f'<i style="position:absolute;left:{(i * 397) % w}px;top:{(i * 211) % 640}px;width:{4 + i % 3 * 2}px;height:{4 + i % 3 * 2}px;border-radius:50%;background:#ffe9a3;opacity:{.35 + (i % 4) * .15}"></i>' for i in range(34))
    keys = "".join(f'<i style="position:absolute;left:{70 + (i % 14) * 146}px;top:{60 + (i // 14) * 104}px;width:128px;height:84px;border-radius:14px;background:#1a2538;box-shadow:inset 0 -6px 0 #0c1422"></i>' for i in range(56))
    lights = "".join(f'<i style="position:absolute;left:{60 + i * 208}px;bottom:-22px;width:70px;height:44px;border-radius:40px 40px 6px 6px;background:#ffe9a3;box-shadow:0 -14px 60px 14px #ffd98a88"></i>' for i in range(10))
    return f'''<div class="n10" style="transform:translate3d({-w // 2 - 60}px,{-h // 2 - 60}px,-420px)"><div style="position:absolute;width:{w + 120}px;height:{h + 160}px;border-radius:46px;background:#22304a;box-shadow:0 60px 160px #000c"></div></div>
<div class="n10" style="transform:translate3d({-w // 2}px,{-h // 2}px,-400px)"><div style="position:absolute;width:{w}px;height:{h}px;overflow:hidden;border-radius:18px;background:radial-gradient(900px 640px at 50% 70%,#3a3f9e,#1d1f5c 60%,#10123c)">{stars}<div style="position:absolute;left:0;right:0;bottom:0;height:200px;background:repeating-linear-gradient(90deg,#7a4a22 0 118px,#8a5529 118px 236px);box-shadow:0 -10px 60px #0008"></div></div></div>
<div class="n10" style="transform:translate3d({-w // 2}px,{-h // 2}px,-150px)"><div style="position:absolute;width:{w}px;height:{h}px;overflow:hidden;border-radius:18px">{curtain("left", w // 2 + 30, h)}{curtain("right", w // 2 + 30, h)}</div></div>
<div class="n10" style="transform:translate3d({-w // 2}px,{-h // 2}px,-60px)"><svg width="{w}" height="130" style="position:absolute;filter:drop-shadow(0 16px 20px #0008)">{folds}<rect width="{w}" height="16" fill="#ffd43b"/></svg><div style="position:absolute;width:{w}px;height:{h}px">{lights}</div></div>
<div class="n10" style="transform:translate3d({-w // 2 - 60}px,{h // 2 + 60}px,-60px) rotateX(78deg);transform-origin:0 0"><div style="position:absolute;width:{w + 120}px;height:760px;border-radius:20px 20px 60px 60px;background:linear-gradient(#2c3c58,#46597c)">{keys}<i style="position:absolute;left:{w // 2 - 260}px;top:510px;width:640px;height:210px;border-radius:26px;background:#22304a"></i></div></div>'''


STAGECSS = """<style>.n10{position:absolute;transform-style:preserve-3d;font-family:Inter}
.str{position:absolute;width:5px;margin-left:-2px;background:linear-gradient(#bff3ff,#ffe9a3);border-radius:3px;box-shadow:0 0 12px #bff3ff}
.bub{position:absolute;border-radius:36px;background:#fff;color:#10253f;font:800 54px/1.25 'Noto Sans Devanagari',Inter;padding:30px 44px;box-shadow:0 30px 80px #000a;white-space:nowrap}.bub small{display:block;font:600 34px/1.3 Inter;color:#5a6b85;margin-top:8px}.bub.j{background:#10253f;color:#fff;box-shadow:0 0 0 5px #58c17c,0 30px 80px #000a}.bub.j small{color:#a9bdd8}
.hi{font-family:'Noto Sans Devanagari',Inter}</style>"""

STAGEJS = r"""
const RC={sleep:'#3b5b8c',listen:'#22d3ff',think:'#ffd43b',speak:'#58c17c',no:'#ff5a5a'};
function ringLife(el,t,st){el.querySelectorAll('.rng').forEach(r=>{const c=RC[st],sp={sleep:1,listen:4,think:6,speak:5,no:7}[st];r.querySelector('g').setAttribute('stroke',c);r.querySelector('.in').setAttribute('stroke',c);r.querySelectorAll('stop').forEach(s=>s.setAttribute('stop-color',c));
 r.querySelectorAll('line').forEach((l,i)=>{const w=Math.abs(Math.sin(t*sp+i*(st==='speak'?.52:.26)));let g=14+(st==='listen'||st==='speak'||st==='no'?46:18)*w;if(st==='think')g=14+46*(((i/48-t*.9)%1+1)%1);l.setAttribute('y2',-118-g);});});}
// where a hand is: the arm turns round the shoulder
function hand(s,t,ph,dance){const a=(s<0?1:-1)*Math.sin(t*(3+dance*4)+ph+(s<0?0:.8))*(9+dance*22)*Math.PI/180,x=s*58,y=-56;return [s*66+x*Math.cos(a)-y*Math.sin(a),-78+x*Math.sin(a)+y*Math.cos(a)];}
function pupLife(p,t,ph,dance){p.querySelectorAll('.armL').forEach(a=>a.setAttribute('transform',`rotate(${Math.sin(t*(3+dance*4)+ph)*(9+dance*22)} -66 -78)`));p.querySelectorAll('.armR').forEach(a=>a.setAttribute('transform',`rotate(${-Math.sin(t*(3+dance*4)+ph+.8)*(9+dance*22)} 66 -78)`));p.querySelectorAll('.spk').forEach((a,i)=>a.setAttribute('r',30+dance*5*Math.abs(Math.sin(t*9+i))));}
"""
