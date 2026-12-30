"""Our own drawings for the invoice video: an evening market. Bills hang on a line with pegs, a big brass scale compares the lines of a bill with its total,
half coins fall into the pan, and a stamp says PAID."""
INK = "#2a1f3d"
_svg = lambda vb, w, h, k, x, y, body, cls="": f'<svg class="{cls}" viewBox="{vb}" width="{w * k:.0f}" height="{h * k:.0f}" style="position:absolute;left:{x * k:.0f}px;top:{y * k:.0f}px;overflow:visible">{body}</svg>'
T = lambda x, y, s, t, c=INK, w=900, a="middle": f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Inter" font-weight="{w}" font-size="{s}" fill="{c}">{t}</text>'


def bill(k=1.0, cls="bil", ok=True, number="001", total="₹26,460"):
    """A bill on the line. Origin = the peg, in the middle of the upper edge."""
    r = "".join(f'<rect x="-84" y="{74 + i * 26}" width="{w}" height="11" rx="5" fill="#cbbfdc"/><rect x="44" y="{74 + i * 26}" width="40" height="11" rx="5" fill="#a596c0"/>' for i, w in enumerate((100, 84, 106)))
    c, m = ("#2c9a5b", '<path d="M-20 0L-6 15L22 -16" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>') if ok else ("#d8433b", '<path d="M-15 -15L15 15M15 -15L-15 15" stroke="#fff" stroke-width="11" stroke-linecap="round"/>')
    return _svg("-120 -20 240 330", 240, 330, k, -120, -20, f'<rect x="-108" y="0" width="216" height="290" rx="8" fill="#fffaf0" stroke="{INK}" stroke-width="6"/>{T(0, 54, 34, "BILL " + number)}{r}<path d="M-84 164H84" stroke="{INK}" stroke-width="4"/>{T(0, 206, 36, total)}<g class="mrk" transform="translate(0 250)"><circle r="33" fill="{c}"/>{m}</g><rect x="-11" y="-20" width="22" height="38" rx="6" fill="#e0a24e" stroke="{INK}" stroke-width="4"/>', cls)


def scale(k=1.0, cls="scl", left=("LINES", "20,947.52"), right=("TOTAL", "20,947.50"), good=False):
    """The brass scale. Origin = the ground. JS: .bm turns, .pl and .pr go up and down, .ndl shows the difference."""
    pan = lambda c, x, a, b, col: f'<g class="{c}"><path d="M{x} -470L{x - 128} -232M{x} -470L{x + 128} -232" stroke="#8d6a1f" stroke-width="7"/><path d="M{x - 150} -232h300q-24 74 -150 74t-150 -74z" fill="#e9b949" stroke="{INK}" stroke-width="6"/><g><rect x="{x - 122}" y="-368" width="244" height="130" rx="14" fill="#fffaf0" stroke="{INK}" stroke-width="6"/>{T(x, -326, 28, a, "#6b5a86", 800)}{T(x, -268, 45, b, col)}</g></g>'
    return _svg("-470 -640 940 650", 940, 650, k, -470, -640, f'<ellipse cx="0" cy="0" rx="210" ry="22" fill="#000" opacity=".25"/><path d="M-170 0q10 -58 120 -64V-500h100V-64q110 6 120 64z" fill="#c98f2b" stroke="{INK}" stroke-width="7"/><path d="M-32 -500V-70h22V-500z" fill="#fff" opacity=".3"/>'
                f'<g class="bm"><rect x="-326" y="-487" width="652" height="30" rx="15" fill="#e9b949" stroke="{INK}" stroke-width="6"/><circle cx="-306" cy="-472" r="15" fill="{INK}"/><circle cx="306" cy="-472" r="15" fill="{INK}"/></g>{pan("pl", -306, *left, "#2c9a5b" if good else "#d8433b")}{pan("pr", 306, *right, INK)}'
                f'<circle cx="0" cy="-545" r="74" fill="#fffaf0" stroke="{INK}" stroke-width="7"/><path d="M-50 -560A52 52 0 0 1 50 -560" stroke="#cbbfdc" stroke-width="8" fill="none"/><g class="ndl"><path d="M0 -532V-598" stroke="#d8433b" stroke-width="10" stroke-linecap="round"/></g><circle cx="0" cy="-532" r="11" fill="{INK}"/>', cls)


def coin(k=1.0, cls="cn", t="½"):
    """A small coin: half a paisa. Origin = its middle."""
    return _svg("-60 -60 120 120", 120, 120, k, -60, -60, f'<circle r="52" fill="#d98b3a" stroke="{INK}" stroke-width="6"/><circle r="38" fill="none" stroke="#f6c98b" stroke-width="5"/>{T(0, 19, 52, t)}', cls)


def stamp(k=1.0, cls="stp"):
    """The stamp. Origin = its lower edge. JS moves it down on the bill."""
    return _svg("-90 -220 180 230", 180, 230, k, -90, -220, f'<circle cx="0" cy="-182" r="34" fill="#8a3b2e" stroke="{INK}" stroke-width="6"/><path d="M-20 -150H20L32 -64H-32z" fill="#a54a39" stroke="{INK}" stroke-width="6"/><rect x="-80" y="-66" width="160" height="60" rx="10" fill="#6d2c22" stroke="{INK}" stroke-width="6"/>', cls)


def paid(k=1.0, cls="pad"):
    return _svg("-130 -60 260 120", 260, 120, k, -130, -60, f'<g transform="rotate(-12)"><rect x="-108" y="-42" width="216" height="84" rx="14" fill="none" stroke="#2c9a5b" stroke-width="10"/>{T(0, 23, 62, "PAID", "#2c9a5b")}</g>', cls)


def table(w=900, h=190, k=1.0, name=""):
    """A wooden counter. Origin = the ground, in the middle; its top is at -h."""
    boards = "".join(f'<path d="M{-w / 2 + i * 90} {-h + 34}V0" stroke="#7a4326" stroke-width="5"/>' for i in range(1, w // 90 + 1))
    return _svg(f"{-w / 2 - 20} {-h - 10} {w + 40} {h + 20}", w + 40, h + 20, k, -w / 2 - 20, -h - 10, f'<rect x="{-w / 2}" y="{-h + 30}" width="{w}" height="{h - 30}" fill="#9a5733" stroke="{INK}" stroke-width="6"/>{boards}<rect x="{-w / 2 - 14}" y="{-h}" width="{w + 28}" height="36" rx="8" fill="#c97b48" stroke="{INK}" stroke-width="6"/>{T(0, -50, 46, name, "#ffe2b8")}', "tab")


def line(w=3400):
    """The rope for the bills, with small lamps. Origin = its left end."""
    lamps = "".join(f'<circle cx="{x}" cy="-88" r="15" fill="#ffd76a"/><circle cx="{x}" cy="-88" r="34" fill="#ffd76a" opacity=".2"/>' for x in range(80, w, 170))
    return f'<svg width="{w}" height="220" viewBox="0 -150 {w} 220" style="position:absolute;left:0;top:-150px;overflow:visible"><path d="M0 -112H{w}" stroke="{INK}" stroke-width="5"/>{lamps}<path d="M0 0H{w}" stroke="#f3dcc0" stroke-width="8"/></svg>'


def market():
    """The street in the evening: sky, houses, stalls with striped cloth, the ground. The ground is y = 300."""
    house = "".join(f'<div style="position:absolute;left:{i * 520}px;bottom:0;width:470px;height:{620 + (i * 137) % 260}px;background:{("#4c3a78", "#5a4289", "#46356f")[i % 3]};border-radius:18px 18px 0 0">' + "".join(f'<div style="position:absolute;left:{60 + c * 130}px;top:{70 + r * 130}px;width:74px;height:86px;border-radius:37px 37px 6px 6px;background:{"#ffd98a" if (i + r * 2 + c) % 3 else "#37295c"}"></div>' for r in range(3) for c in range(3)) + "</div>" for i in range(14))
    cols = ("#e5564d", "#12a594", "#f0953c", "#2f6fd0", "#c0498f")
    stall = "".join(f'<div style="position:absolute;left:{120 + i * 760}px;bottom:0;width:560px;height:430px"><div style="position:absolute;left:20px;right:20px;top:96px;bottom:0;background:#3a2a5c"></div>' + "".join(f'<div style="position:absolute;left:{48 + n * 96}px;top:{200 + (n % 2) * 14}px;width:78px;height:{96 - (n % 2) * 14}px;border-radius:12px 12px 4px 4px;background:{cols[(i + n + 1) % 5]}"></div>' for n in range(5)) + f'<div style="position:absolute;left:0;right:0;bottom:0;height:134px;background:#8b5333"></div><div style="position:absolute;left:0;right:0;top:0;height:124px;border-radius:16px 16px 40px 40px;background:repeating-linear-gradient(90deg,{cols[i % 5]} 0 70px,#fff3df 70px 140px)"></div></div>' for i in range(10))
    return ('<div class="h12" style="transform:translate3d(0,300px,-1500px)"><div style="position:absolute;left:-4600px;top:-2600px;width:9200px;height:2600px;background:linear-gradient(#2b1f57,#6b3f86 52%,#e88a6a 88%,#ffc07a)"></div>'
            f'<div style="position:absolute;left:-3600px;top:-1000px;width:7300px;height:1000px">{house}</div></div>'
            f'<div class="h12" style="transform:translate3d(0,300px,-900px)"><div style="position:absolute;left:-3700px;top:-430px;width:7600px;height:430px">{stall}</div></div>'
            '<div class="h12" style="transform:translate3d(0,300px,-1500px) rotateX(-90deg)"><div style="position:absolute;left:-4600px;top:-3200px;width:9200px;height:3200px;background:repeating-linear-gradient(90deg,#8a5f77 0 196px,#7d546b 196px 200px)"></div></div>')


BAZJS = r"""const tilt=(el,d)=>{const y=Math.sin(d*Math.PI/180)*306;el.querySelectorAll('.bm').forEach(e=>e.setAttribute('transform',`rotate(${d} 0 -472)`));el.querySelectorAll('.pl').forEach(e=>e.setAttribute('transform',`translate(0 ${-y})`));el.querySelectorAll('.pr').forEach(e=>e.setAttribute('transform',`translate(0 ${y})`));el.querySelectorAll('.ndl').forEach(e=>e.setAttribute('transform',`rotate(${d*3.4} 0 -532)`));};
"""
