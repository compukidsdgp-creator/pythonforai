"""Our own drawings for the quotation video: a bright little workshop with a belt. A letter comes in, the robot reads it, the price machine looks into the price list,
a glass case locks the finished quotation, and one big button turns it into an order box with four lamps."""
import html

INK = "#22304a"
_svg = lambda vb, w, h, k, x, y, body, cls="": f'<svg class="{cls}" viewBox="{vb}" width="{w * k:.0f}" height="{h * k:.0f}" style="position:absolute;left:{x * k:.0f}px;top:{y * k:.0f}px;overflow:visible">{body}</svg>'


def letter(k=1.0, cls="ltr", lines=("60 kurtas", "20 M", "25 L", "15 XL")):
    """The request. Origin = the middle of the lower edge."""
    t = "".join(f'<text x="-88" y="{-206 + i * 50}" font-family="Inter" font-weight="{900 if not i else 700}" font-size="{36 if not i else 34}" fill="{INK}">{html.escape(x)}</text>' for i, x in enumerate(lines))
    return _svg("-120 -270 240 280", 240, 280, k, -120, -270, f'<path d="M-112 -262H112V0H-112z" fill="#fff7d6" stroke="{INK}" stroke-width="6"/><path d="M-112 -262H112L82 -232H-112z" fill="#ffd43b" opacity=".55"/>{t}', cls)


def sheet(k=1.0, cls="sht", number="Q-001", total="₹25,200"):
    """The quotation. Origin = the middle of the lower edge."""
    r = "".join(f'<rect x="-88" y="{-190 + i * 26}" width="{w}" height="11" rx="5" fill="#c4d0e0"/><rect x="44" y="{-190 + i * 26}" width="44" height="11" rx="5" fill="#8fa6c6"/>' for i, w in enumerate((104, 92, 110)))
    return _svg("-120 -290 240 300", 240, 300, k, -120, -290, f'<rect x="-112" y="-284" width="224" height="284" rx="8" fill="#fff" stroke="{INK}" stroke-width="6"/><path d="M-112 -276q0 -8 8 -8h208q8 0 8 8v52h-224z" fill="#2f6fd0"/><text x="0" y="-238" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#fff">{number}</text>{r}<text x="0" y="-52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="{INK}">{total}</text><rect x="-60" y="-34" width="120" height="16" rx="8" fill="#ffd43b"/>', cls)


def case(k=1.0, cls="cas"):
    """The glass case with a lock. Origin = the floor of the case. JS: .lk goes up and down."""
    return _svg("-170 -370 340 380", 340, 380, k, -170, -370, f'<rect x="-150" y="-320" width="300" height="312" rx="22" fill="#bfe8ff" opacity=".28" stroke="#e9f7ff" stroke-width="9"/><path d="M-116 -292L-58 -292L-128 -120V-250z" fill="#fff" opacity=".45"/><rect x="-166" y="-16" width="332" height="26" rx="10" fill="{INK}"/><g class="lk"><path d="M-26 -326v-20a26 26 0 0 1 52 0v20" fill="none" stroke="#8a94a6" stroke-width="13"/><rect x="-42" y="-330" width="84" height="66" rx="14" fill="#ffc62e" stroke="{INK}" stroke-width="6"/><circle cx="0" cy="-300" r="9" fill="{INK}"/><path d="M0 -300v16" stroke="{INK}" stroke-width="8" stroke-linecap="round"/></g>', cls)


def pricer(k=1.0, cls="prc"):
    """The price machine: three reels and the price list on its side. Origin = the ground, in the middle. JS: .rl moves."""
    reels = "".join(f'<g transform="translate({-93 + i * 66} -330)"><rect width="58" height="84" rx="8" fill="#fff"/><svg x="0" y="0" width="58" height="84" viewBox="0 0 58 84"><g class="rl" data-i="{i}">' + "".join(f'<text x="29" y="{62 + n * 84}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="60" fill="{INK}">{d}</text>' for n, d in enumerate(digits)) + "</g></svg></g>" for i, digits in enumerate(("444", "952", "000")))      # 490 > 450 > 420
    return _svg("-190 -430 380 440", 380, 440, k, -190, -430, f'<path d="M-150 -400h300q26 0 26 26V0H88V-150q0 -18 -18 -18H-70q-18 0 -18 18V0H-176V-374q0 -26 26 -26z" fill="#12a594"/><path d="M-150 -400h60V0h-86V-374q0 -26 26 -26z" fill="#fff" opacity=".13"/><rect x="-116" y="-352" width="232" height="128" rx="18" fill="{INK}"/><text x="-104" y="-370" font-family="Inter" font-weight="900" font-size="26" fill="#fff">PRICE LIST</text>{reels}<circle cx="128" cy="-376" r="13" fill="#ffd43b"/>', cls)


def button(k=1.0, cls="btn"):
    """The big YES. Origin = the ground. JS: .cap goes down."""
    return _svg("-130 -190 260 200", 260, 200, k, -130, -190, f'<path d="M-116 0L-92 -84H92L116 0z" fill="{INK}"/><ellipse cx="0" cy="-86" rx="92" ry="22" fill="#3a4a68"/><g class="cap"><path d="M-74 -92V-122a74 24 0 0 1 148 0v30a74 20 0 0 1 -148 0z" fill="#1f9d57"/><ellipse cx="0" cy="-124" rx="74" ry="26" fill="#46d17f"/><text x="0" y="-111" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#0c3a20">YES</text></g>', cls)


def box(k=1.0, cls="obx", number="ORDER 001"):
    """The order. Origin = the middle of the lower edge. JS: .lm are the four lamps."""
    lamps = "".join(f'<circle class="lm" data-i="{i}" cx="{-78 + i * 52}" cy="-44" r="15" fill="#46d17f" opacity=".18"/><circle cx="{-78 + i * 52}" cy="-44" r="15" fill="none" stroke="{INK}" stroke-width="5"/>' for i in range(4))
    return _svg("-140 -230 280 240", 280, 240, k, -140, -230, f'<path d="M-126 -190H126V0H-126z" fill="#d99a5b" stroke="{INK}" stroke-width="6"/><path d="M-126 -190L-98 -222H98L126 -190z" fill="#eeb67b" stroke="{INK}" stroke-width="6"/><rect x="-22" y="-222" width="44" height="70" fill="#f7d9a8"/><rect x="-104" y="-142" width="208" height="62" rx="8" fill="#fff"/><text x="0" y="-100" text-anchor="middle" font-family="Inter" font-weight="900" font-size="33" fill="{INK}">{number}</text>{lamps}', cls)


def belt(w=5200, cls="blt"):
    """Origin = the top edge, in the middle. JS: .sl moves the slats."""
    slats = "".join(f'<rect x="{-w / 2 + i * 80}" y="4" width="8" height="30" fill="#4b5f82"/>' for i in range(w // 80 + 2))
    legs = "".join(f'<path d="M{x} 40V210" stroke="{INK}" stroke-width="22"/><circle cx="{x}" cy="58" r="22" fill="#7d8ea9"/>' for x in range(-w // 2 + 200, w // 2, 520))
    return f'<svg class="{cls}" viewBox="{-w / 2} 0 {w} 214" width="{w}" height="214" style="position:absolute;left:{-w / 2:.0f}px;top:0;overflow:hidden">{legs}<rect x="{-w / 2}" y="0" width="{w}" height="38" rx="14" fill="#2f3f5e"/><g class="sl">{slats}</g><rect x="{-w / 2}" y="34" width="{w}" height="12" fill="#ffd43b"/></svg>'


def hall():
    """A bright room with high windows, shelves with cloth, and a floor. The floor is y = 300."""
    win = "".join(f'<div style="position:absolute;left:{200 + i * 900}px;top:250px;width:520px;height:560px;border-radius:260px 260px 14px 14px;background:linear-gradient(#bfe6ff,#eaf8ff);border:22px solid #fff;box-sizing:border-box"><div style="position:absolute;left:227px;top:0;width:20px;height:100%;background:#fff"></div><div style="position:absolute;left:0;top:270px;width:100%;height:20px;background:#fff"></div></div>' for i in range(8))
    cols = ("#e5564d", "#2f6fd0", "#ffd43b", "#12a594", "#f0953c", "#9a70e0")
    shelf = "".join(f'<div style="position:absolute;left:{760 + i * 900}px;top:{520 + r * 170}px;width:300px;height:18px;background:#b07a45"></div>' + "".join(f'<div style="position:absolute;left:{774 + i * 900 + n * 70}px;top:{424 + r * 170}px;width:58px;height:96px;border-radius:10px;background:{cols[(n + r + i) % 6]}"></div>' for n in range(4)) for i in range(7) for r in range(2))
    return (f'<div class="h12" style="transform:translate3d(0,300px,-900px)"><div style="position:absolute;left:-3600px;top:-1500px;width:7200px;height:1500px;background:linear-gradient(#ffe9c7,#ffd9a3)">{win}{shelf}</div><div style="position:absolute;left:-3600px;top:-90px;width:7200px;height:90px;background:#d98f4e"></div></div>'
            '<div class="h12" style="transform:translate3d(0,300px,-900px) rotateX(-90deg)"><div style="position:absolute;left:-3600px;top:-2600px;width:7200px;height:2600px;background:repeating-linear-gradient(90deg,#8ecfc2 0 238px,#7cc3b5 238px 240px)"></div></div>')


WORJS = r"""const roll=(el,v)=>{el.querySelectorAll('.sl').forEach(e=>e.setAttribute('transform',`translate(${v%80} 0)`));};
const reels=(el,u)=>{el.querySelectorAll('.rl').forEach(e=>{const i=+e.dataset.i,x=Math.max(0,Math.min(1,u*1.5-i*.25));e.setAttribute('transform',`translate(0 ${-84*2*(x<1?1-Math.pow(1-x,3):1)})`);});};
const lamps=(el,n)=>{el.querySelectorAll('.lm').forEach(e=>e.setAttribute('opacity',Math.max(.12,Math.min(1,n-+e.dataset.i))));};
"""
