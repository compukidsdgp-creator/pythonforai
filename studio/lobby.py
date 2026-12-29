"""Our own drawings for the WhatsApp desk video: the lobby of a small hotel. Every guest is a message, the robot at the desk is the bot,
the pigeonholes hold the answers that the owner wrote, the brass bell calls a person, the seal at the door is Meta's signature."""
import html

GC = {"red": "#e0524a", "blue": "#3f7fe0", "green": "#35a86c", "purple": "#8f63d6", "orange": "#ee8f35", "teal": "#23a3ad", "pink": "#e06a9c"}


def robot(k=1.0, cls="rob"):
    """The receptionist. Origin = the edge of the desk, in the middle. JS: .eye blinks, .arm turns, .crd is the card in its hand."""
    return f'''<svg class="{cls}" viewBox="-170 -400 340 410" width="{340 * k:.0f}" height="{410 * k:.0f}" style="position:absolute;left:{-170 * k:.0f}px;top:{-400 * k:.0f}px;overflow:visible"><path d="M-88 6V-120q0 -40 40 -40h96q40 0 40 40V6z" fill="#1f5fae"/><path d="M-88 6V-120q0 -40 40 -40h20V6z" fill="#fff" opacity=".1"/><path d="M-22 -158L0 -128L22 -158z" fill="#ffd43b"/><circle cx="0" cy="-92" r="8" fill="#ffd43b"/><circle cx="0" cy="-54" r="8" fill="#ffd43b"/><rect x="-16" y="-184" width="32" height="30" fill="#9fb2c9"/>
<rect x="-94" y="-324" width="188" height="146" rx="52" fill="#eef4fb"/><rect x="-72" y="-296" width="144" height="88" rx="38" fill="#0f2036"/><g class="eye"><circle cx="-32" cy="-254" r="14" fill="#6be3ff"/><circle cx="32" cy="-254" r="14" fill="#6be3ff"/></g><path d="M-18 -224q18 14 36 0" stroke="#6be3ff" stroke-width="6" fill="none" stroke-linecap="round"/><rect x="-108" y="-276" width="16" height="50" rx="8" fill="#9fb2c9"/><rect x="92" y="-276" width="16" height="50" rx="8" fill="#9fb2c9"/>
<path d="M-60 -322q0 -44 60 -44t60 44z" fill="#ffd43b"/><rect x="-74" y="-330" width="148" height="16" rx="8" fill="#e2b52a"/><circle cx="0" cy="-372" r="12" fill="#e2b52a"/><g class="arm" transform="rotate(0 82 -126)"><path d="M82 -126L138 -70" stroke="#1f5fae" stroke-width="30" stroke-linecap="round"/><circle cx="142" cy="-66" r="18" fill="#eef4fb"/></g><path d="M-82 -126L-128 -48" stroke="#1f5fae" stroke-width="30" stroke-linecap="round"/><circle cx="-130" cy="-44" r="18" fill="#eef4fb"/></svg>'''


def guest(col="red", k=1.0, cls="gst"):
    """A guest without a face, only a figure with a bag. Origin = the feet."""
    c = GC[col]
    return f'''<svg class="{cls}" viewBox="-90 -330 180 340" width="{180 * k:.0f}" height="{340 * k:.0f}" style="position:absolute;left:{-90 * k:.0f}px;top:{-330 * k:.0f}px;overflow:visible"><ellipse cx="0" cy="2" rx="66" ry="11" fill="#000" opacity=".22"/><rect x="-32" y="-86" width="24" height="86" rx="10" fill="#2a3a55"/><rect x="8" y="-86" width="24" height="86" rx="10" fill="#2a3a55"/><path d="M-52 -80V-190q0 -44 44 -44h16q44 0 44 44V-80q0 12 -12 12H-40q-12 0 -12 -12z" fill="{c}"/><path d="M-52 -80V-190q0 -44 44 -44h4V-68H-40q-12 0 -12 -12z" fill="#fff" opacity=".12"/><circle cx="0" cy="-278" r="40" fill="#c98f62"/><path d="M-41 -284q2 -44 41 -44t41 44q-18 -16 -41 -16t-41 16z" fill="#2b2320"/><rect x="42" y="-138" width="42" height="50" rx="7" fill="#7a4a2a"/><path d="M50 -138q13 -26 26 0" stroke="#7a4a2a" stroke-width="7" fill="none"/></svg>'''


def owner(k=1.0, cls="own"):
    """The owner of the shop. Origin = the feet."""
    return f'''<svg class="{cls}" viewBox="-100 -340 200 350" width="{200 * k:.0f}" height="{350 * k:.0f}" style="position:absolute;left:{-100 * k:.0f}px;top:{-340 * k:.0f}px;overflow:visible"><ellipse cx="0" cy="2" rx="70" ry="11" fill="#000" opacity=".22"/><rect x="-34" y="-90" width="26" height="90" rx="10" fill="#14233b"/><rect x="8" y="-90" width="26" height="90" rx="10" fill="#14233b"/><path d="M-58 -78V-196q0 -44 46 -44h24q46 0 46 44V-78q0 12 -12 12H-46q-12 0 -12 -12z" fill="#ffd43b"/><path d="M-20 -240L0 -200L20 -240z" fill="#fff"/><circle cx="0" cy="-284" r="42" fill="#a9714a"/><path d="M-43 -288q0 -48 43 -48t43 48q-14 -20 -43 -20t-43 20z" fill="#1d1816"/><path d="M-46 -282a46 46 0 0 1 92 0" stroke="#22304a" stroke-width="9" fill="none"/><rect x="-54" y="-292" width="16" height="32" rx="8" fill="#22304a"/><rect x="38" y="-292" width="16" height="32" rx="8" fill="#22304a"/><path d="M-46 -262q6 24 30 24" stroke="#22304a" stroke-width="6" fill="none"/></svg>'''


def bell(k=1.0, cls="bll"):
    """The brass bell on the desk. JS: .dome shakes, .ring rings."""
    return f'''<svg class="{cls}" viewBox="-90 -130 180 140" width="{180 * k:.0f}" height="{140 * k:.0f}" style="position:absolute;left:{-90 * k:.0f}px;top:{-130 * k:.0f}px;overflow:visible"><g class="ring" fill="none" stroke="#ffd43b" stroke-width="8" stroke-linecap="round" opacity="0"><path d="M-78 -92q-18 -20 -14 -48M78 -92q18 -20 14 -48M-104 -84q-26 -32 -20 -72M104 -84q26 -32 20 -72"/></g><rect x="-66" y="-14" width="132" height="16" rx="7" fill="#5b3a1e"/><g class="dome"><path d="M-56 -16q0 -66 56 -66t56 66z" fill="#e8b93a"/><path d="M-44 -22q2 -46 30 -52" stroke="#fff" stroke-width="7" fill="none" opacity=".55" stroke-linecap="round"/><rect x="-6" y="-98" width="12" height="18" fill="#b88a1f"/><circle cx="0" cy="-102" r="12" fill="#e8b93a"/></g></svg>'''


def holes(titles, k=1.0, cls="hol"):
    """The wall with the owner's answers. JS: .hc[data-i] is one pigeonhole."""
    w, h, out = 250, 150, ""
    for i, t in enumerate(titles):
        x, y = (i % 4) * (w + 14), (i // 4) * (h + 14)
        out += f'<g class="hc" data-i="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#3b2413"/><rect class="gl" x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#ffd43b" opacity="0"/><rect class="cd" x="{x + 24}" y="{y + 38}" width="{w - 48}" height="{h - 46}" rx="8" fill="#fdf8ea"/><circle cx="{x + 30}" cy="{y + 26}" r="19" fill="#ffd43b"/><text x="{x + 30}" y="{y + 34}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="24" fill="#10253f">{i + 1}</text><text x="{x + w / 2}" y="{y + 100}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="27" fill="#10253f">{html.escape(t)}</text></g>'
    W, H = 4 * w + 3 * 14, 2 * h + 14
    return f'<svg class="{cls}" viewBox="-26 -26 {W + 52} {H + 52}" width="{(W + 52) * k:.0f}" height="{(H + 52) * k:.0f}" style="position:absolute;left:{-(W + 52) * k / 2:.0f}px;top:{-(H + 52) * k:.0f}px;overflow:visible"><rect x="-26" y="-26" width="{W + 52}" height="{H + 52}" rx="18" fill="#8a5a2f"/><rect x="-26" y="-26" width="{W + 52}" height="12" rx="6" fill="#a87443"/>{out}</svg>'


def counter(w=1300, h=230, k=1.0, name="RECEPTION"):
    """Origin = the top edge, in the middle."""
    return f'<svg viewBox="{-w / 2} -18 {w} {h + 18}" width="{w * k:.0f}" height="{(h + 18) * k:.0f}" style="position:absolute;left:{-w * k / 2:.0f}px;top:{-18 * k:.0f}px;overflow:visible"><rect x="{-w / 2 - 16}" y="-18" width="{w + 32}" height="28" rx="10" fill="#c98f55"/><rect x="{-w / 2}" y="10" width="{w}" height="{h - 10}" fill="#7a4a2a"/>' + "".join(f'<rect x="{-w / 2 + 24 + i * (w - 48) / 6 + 8:.0f}" y="36" width="{(w - 48) / 6 - 16:.0f}" height="{h - 66}" rx="8" fill="#8d5a34"/>' for i in range(6)) + f'<rect x="-190" y="66" width="380" height="74" rx="12" fill="#e8b93a"/><text x="0" y="118" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" letter-spacing="4" fill="#3b2413">{name}</text></svg>'


def door(k=1.0, name="OFFICIAL ENTRANCE", good=True):
    """Origin = the floor, in the middle."""
    a, b = ("#2f9e63", "#eaf7ef") if good else ("#b3392f", "#f7e6e4")
    return f'''<svg viewBox="-230 -640 460 650" width="{460 * k:.0f}" height="{650 * k:.0f}" style="position:absolute;left:{-230 * k:.0f}px;top:{-640 * k:.0f}px;overflow:visible"><path d="M-190 0V-420a190 190 0 0 1 380 0V0z" fill="#8a5a2f"/><path d="M-150 0V-416a150 150 0 0 1 300 0V0z" fill="{"#ffe9b0" if good else "#1c1a24"}"/><rect x="-226" y="-636" width="452" height="84" rx="14" fill="{a}"/><text x="0" y="-580" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="{b}">{name}</text>{'<circle cx="0" cy="-360" r="0"/>' if good else '<path d="M-150 -300L150 -120M-150 -120L150 -300" stroke="#b3392f" stroke-width="26"/>'}</svg>'''


def seal(k=1.0, ok=True, cls="sel"):
    c = "#35a86c" if ok else "#d9453b"
    pts = " ".join(f"{(84 if i % 2 else 70) * __import__('math').cos(i * 3.14159 / 12):.0f},{(84 if i % 2 else 70) * __import__('math').sin(i * 3.14159 / 12):.0f}" for i in range(24))
    mark = '<path d="M-34 2L-10 28L36 -26" stroke="#fff" stroke-width="17" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' if ok else '<path d="M-28 -28L28 28M28 -28L-28 28" stroke="#fff" stroke-width="17" stroke-linecap="round"/>'
    return f'<svg class="{cls}" viewBox="-90 -90 180 180" width="{180 * k:.0f}" height="{180 * k:.0f}" style="position:absolute;left:{-90 * k:.0f}px;top:{-90 * k:.0f}px;overflow:visible"><polygon points="{pts}" fill="{c}"/>{mark}</svg>'


def room():
    """Back wall, floor, a plant and two lamps. The floor is y = 300."""
    wall = '<div class="h12" style="transform:translate3d(0,300px,-760px)"><div style="position:absolute;left:-3600px;top:-1500px;width:7200px;height:1500px;background:linear-gradient(#143349,#1d4a5e 70%,#17394c)"></div><div style="position:absolute;left:-3600px;top:-230px;width:7200px;height:230px;background:repeating-linear-gradient(90deg,#5d3a20 0 150px,#6b4527 150px 300px)"></div><div style="position:absolute;left:-3600px;top:-242px;width:7200px;height:16px;background:#a87443"></div></div>'
    floor = '<div class="h12" style="transform:translate3d(0,300px,-760px) rotateX(-90deg)"><div style="position:absolute;left:-3600px;top:-2400px;width:7200px;height:2400px;background:conic-gradient(#d9c9a8 25%,#c8b48d 0 50%,#d9c9a8 0 75%,#c8b48d 0) 0 0/240px 240px"></div></div>'
    lamp = lambda x: f'<div class="h12" style="transform:translate3d({x}px,-640px,-500px)"><div style="position:absolute;left:-3px;top:-500px;width:6px;height:500px;background:#e8b93a"></div><div style="position:absolute;left:-80px;top:0;width:160px;height:80px;border-radius:80px 80px 12px 12px;background:#ffe08a;box-shadow:0 30px 130px 50px #ffdf8a66"></div></div>'
    plant = lambda x, z: f'<div class="h12" style="transform:translate3d({x}px,300px,{z}px)"><svg viewBox="-90 -330 180 340" width="180" height="340" style="position:absolute;left:-90px;top:-330px;overflow:visible"><path d="M0 -90Q-70 -180 -84 -290M0 -90Q-20 -200 -8 -326M0 -90Q60 -180 84 -280M0 -90Q-90 -120 -100 -190M0 -90Q90 -130 104 -190" stroke="#3a9a5f" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M-50 -96H50L36 0H-36z" fill="#b5533c"/></svg></div>'
    rug = '<div class="h12" style="transform:translate3d(0,297px,60px) rotateX(-90deg)"><div style="position:absolute;left:-760px;top:-200px;width:1520px;height:420px;border-radius:24px;background:#8f2f3a;box-shadow:inset 0 0 0 14px #e8b93a,inset 0 0 0 30px #8f2f3a,inset 0 0 0 34px #e8b93a"></div></div>'
    return wall + floor + rug + lamp(-900) + lamp(0) + lamp(900) + plant(-1000, -560) + plant(1010, -560)


LOBCSS = """<style>.h12{position:absolute;transform-style:preserve-3d;font-family:Inter}
.say3{position:absolute;transform:translate(-50%,-100%);background:#fff;color:#10253f;border-radius:26px 26px 26px 6px;padding:20px 32px;font:800 44px/1.2 Inter;white-space:nowrap;box-shadow:0 16px 44px #0009}.say3.b{background:#d9fdd3;border-radius:26px 26px 6px 26px}.say3 small{display:block;font:600 27px Inter;color:#51617a}
.ph{position:absolute;border-radius:28px;background:#efe7dc;box-shadow:0 30px 80px #0009,inset 0 0 0 10px #14233b;font-family:Inter;overflow:hidden;color:#10253f}.ph .top{background:#1f6f5c;color:#fff;font:800 32px/84px Inter;padding:0 40px}.ph .m{position:absolute;border-radius:20px;padding:18px 26px;font:600 32px/1.35 Inter;box-shadow:0 3px 8px #0003}.ph .c{left:36px;background:#fff}.ph .o{right:36px;background:#d9fdd3}
.ui{position:absolute;border-radius:20px;background:#fff;color:#1b2a41;box-shadow:0 30px 80px #0008;font-family:Inter}
.bub{position:absolute;border-radius:36px;background:#fff;color:#10253f;font:800 54px/1.25 Inter;padding:30px 44px;box-shadow:0 30px 80px #000a;white-space:nowrap}.bub small{display:block;font:600 34px/1.3 Inter;color:#5a6b85;margin-top:8px}</style>"""

LOBJS = r"""
function rob(e,t,up){const b=(t%3.1)<.12?.1:1;e.querySelectorAll('.eye').forEach(x=>x.setAttribute('transform',`translate(0 ${-254*(1-b)}) scale(1 ${b})`));e.querySelectorAll('.arm').forEach(x=>x.setAttribute('transform',`rotate(${-150*up} 82 -126)`));}
function ringb(e,t,on){e.querySelectorAll('.dome').forEach(x=>x.setAttribute('transform',`rotate(${on*7*Math.sin(t*46)} 0 -16)`));e.querySelectorAll('.ring').forEach(x=>x.setAttribute('opacity',on*(.5+.5*Math.sin(t*18))));}
function hole(e,i,v){e.querySelectorAll('.hc').forEach(x=>{const o=+x.dataset.i===i?v:0;x.querySelector('.gl').setAttribute('opacity',o*.9);x.querySelector('.cd').setAttribute('transform',`translate(0 ${-14*o})`);});}
"""
