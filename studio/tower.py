"""Our own drawings for the support desk video: a small airport in the evening. Every plane is a mail, its tank is the time that is left,
the tower is the desk, the robot looks into the rule book (the shop's documents), and a person switches the light to green."""
import html

PC = {"red": "#e5564d", "blue": "#4b8bf0", "green": "#3fb878", "purple": "#9a70e0", "orange": "#f0953c", "teal": "#2fb0ba"}


def plane(col="blue", k=1.0, tank=.8, cls="pln", left=False):
    """A plane that carries a letter. Origin = the middle of the body. JS: .prp turns, .fu is the tank (width in percent of 120), .lt blinks."""
    c = PC[col]
    fc = "#ef4444" if tank < .3 else "#ffb020" if tank < .55 else "#58c17c"
    flip = 'transform="scale(-1,1)"' if left else ""
    return f'''<svg class="{cls}" viewBox="-200 -170 400 270" width="{400 * k:.0f}" height="{270 * k:.0f}" style="position:absolute;left:{-200 * k:.0f}px;top:{-170 * k:.0f}px;overflow:visible"><g {flip}><path d="M-160 -14L-186 -96H-138L-96 -26z" fill="{c}"/><path d="M-170 -4Q-160 -44 -60 -48H70Q150 -46 172 0Q150 40 70 42H-40Q-140 34 -170 -4z" fill="#f4f7fb"/><path d="M-170 -4Q-140 34 -40 42H70Q150 40 172 0z" fill="{c}" opacity=".9"/><path d="M92 -44Q146 -36 158 -10H96z" fill="#16304f"/><path d="M-30 14L-86 84H-28L46 14z" fill="{c}"/><path d="M-30 14L-86 84H-28L46 14z" fill="#000" opacity=".16"/>
<rect x="-86" y="-34" width="108" height="66" rx="7" fill="#fffaf0" stroke="#10253f" stroke-width="5"/><path d="M-84 -31L-32 8L20 -31" stroke="#10253f" stroke-width="5" fill="none"/><g class="prp"><ellipse cx="180" cy="0" rx="7" ry="50" fill="#cfd9e6" opacity=".9"/></g><circle cx="176" cy="0" r="11" fill="#10253f"/><circle class="lt" cx="-170" cy="-98" r="8" fill="#ff5a4f"/></g>
<g transform="translate(-66 -146)"><rect x="-8" y="-8" width="148" height="42" rx="12" fill="#0b1a2d" stroke="#fff" stroke-opacity=".5" stroke-width="3"/><rect class="fu" x="6" y="6" width="{120 * tank:.0f}" height="14" rx="6" fill="{fc}"/></g></svg>'''


def tower(k=1.0):
    """Origin = the ground, in the middle."""
    glass = "".join(f'<path d="M{-150 + i * 60} -560L{-128 + i * 51.2:.0f} -452H{-128 + (i + 1) * 51.2:.0f}L{-150 + (i + 1) * 60} -560z" fill="#ffe9a8" stroke="#22304a" stroke-width="7"/>' for i in range(5))
    return f'''<svg viewBox="-200 -720 400 730" width="{400 * k:.0f}" height="{730 * k:.0f}" style="position:absolute;left:{-200 * k:.0f}px;top:{-720 * k:.0f}px;overflow:visible"><path d="M-74 0L-54 -440H54L74 0z" fill="#dfe7f1"/><path d="M0 0V-440H54L74 0z" fill="#b8c6d8"/><g fill="#5a7396"><rect x="-14" y="-380" width="28" height="44" rx="6"/><rect x="-14" y="-280" width="28" height="44" rx="6"/><rect x="-14" y="-180" width="28" height="44" rx="6"/></g><rect x="-36" y="-92" width="72" height="92" rx="8" fill="#22304a"/><path d="M-140 -452H140L112 -410H-112z" fill="#35507c"/>{glass}<path d="M-172 -560H172L140 -598H-140z" fill="#e5564d"/><path d="M0 -598V-690" stroke="#cfd9e6" stroke-width="8"/><circle class="tl" cx="0" cy="-694" r="13" fill="#ff5a4f"/></svg>'''


def book(k=1.0, title="RULE BOOK", lines=("Exchange", "Delivery", "Money back")):
    """The shop's documents. Origin = the middle of the lower edge."""
    t = "".join(f'<text x="24" y="{-128 + i * 40}" font-family="Inter" font-weight="700" font-size="25" fill="#33230f">{html.escape(x)}</text>' for i, x in enumerate(lines))
    r = "".join(f'<rect x="-168" y="{-146 + i * 26}" width="{(130, 110, 138, 96, 120)[i]}" height="10" rx="5" fill="#cdbf9f"/>' for i in range(5))
    return f'<svg viewBox="-200 -220 400 230" width="{400 * k:.0f}" height="{230 * k:.0f}" style="position:absolute;left:{-200 * k:.0f}px;top:{-220 * k:.0f}px;overflow:visible"><path d="M-196 -190Q-100 -214 0 -182Q100 -214 196 -190V0Q100 -22 0 6Q-100 -22 -196 0z" fill="#8f2f3a"/><path d="M-184 -196Q-94 -214 0 -184V-4Q-94 -30 -184 -12z" fill="#fdf8ea"/><path d="M184 -196Q94 -214 0 -184V-4Q94 -30 184 -12z" fill="#fffdf5"/><path d="M0 -184V-4" stroke="#d9c9a8" stroke-width="4"/>{r}{t}<rect x="-100" y="-216" width="200" height="0" fill="none"/></svg>'


def lamp(k=1.0, cls="lmp"):
    """The light for the pilot. Origin = the ground. JS: .rd and .gn change their opacity."""
    return f'<svg class="{cls}" viewBox="-70 -330 140 340" width="{140 * k:.0f}" height="{340 * k:.0f}" style="position:absolute;left:{-70 * k:.0f}px;top:{-330 * k:.0f}px;overflow:visible"><rect x="-9" y="-150" width="18" height="150" fill="#5a7396"/><rect x="-56" y="-322" width="112" height="190" rx="26" fill="#10253f" stroke="#5a7396" stroke-width="7"/><circle cx="0" cy="-272" r="33" fill="#3a1a1e"/><circle cx="0" cy="-184" r="33" fill="#12331f"/><circle class="rd" cx="0" cy="-272" r="33" fill="#ff5a4f"/><circle class="gn" cx="0" cy="-184" r="33" fill="#4be08a" opacity="0"/></svg>'


def field():
    """Evening sky, hills, grass and the runway along x. The ground is y = 300."""
    import random
    R = random.Random(4)
    stars = "".join(f'<i style="position:absolute;left:{R.randint(0, 7200)}px;top:{R.randint(0, 900)}px;width:{(s := R.choice((4, 5, 7)))}px;height:{s}px;border-radius:50%;background:#fff;opacity:{R.choice((.4, .6, .9))}"></i>' for _ in range(110))
    sky = f'<div class="h12" style="transform:translate3d(0,300px,-1500px)"><div style="position:absolute;left:-3600px;top:-2300px;width:7200px;height:2300px;background:linear-gradient(#0f1f4a,#33407f 48%,#a65f7f 78%,#f2a26a 97%)">{stars}</div><svg style="position:absolute;left:-3600px;top:-420px" width="7200" height="420" viewBox="0 0 7200 420"><path d="M0 420V250Q500 60 1100 220T2300 170T3500 240T4700 120T5900 230T7200 160V420z" fill="#3b3560"/><path d="M0 420V340Q700 200 1500 330T3200 300T5000 340T7200 290V420z" fill="#2a2b4d"/></svg></div>'
    ground = '<div class="h12" style="transform:translate3d(0,300px,-1500px) rotateX(-90deg)"><div style="position:absolute;left:-3600px;top:-3000px;width:7200px;height:3000px;background:linear-gradient(0deg,#25493f,#2f6350)"></div><div style="position:absolute;left:-3600px;top:-1700px;width:7200px;height:420px;background:#2b3444;box-shadow:0 0 0 12px #e8edf5"></div>' + "".join(f'<div style="position:absolute;left:{-3500 + i * 300}px;top:-1505px;width:170px;height:26px;background:#eef3fa"></div>' for i in range(24)) + "</div>"
    lights = "".join(f'<div class="h12" style="transform:translate3d({-2600 + i * 260}px,292px,{z}px)"><div style="position:absolute;left:-8px;top:-8px;width:16px;height:16px;border-radius:50%;background:#ffe27a;box-shadow:0 0 26px 10px #ffd86a88"></div></div>' for i in range(21) for z in (195,))
    return sky + ground + lights


TOWCSS = "<style>.fuelk{position:absolute;font:800 26px Inter;color:#fff}</style>"
TOWJS = r"""const spin=(el,t)=>{el.querySelectorAll('.prp').forEach((e,i)=>e.setAttribute('transform',`translate(180 0) scale(1 ${.35+.65*Math.abs(Math.sin(t*31+i))}) translate(-180 0)`));el.querySelectorAll('.lt').forEach((e,i)=>e.setAttribute('opacity',(t*1.3+i*.37)%1<.5?1:.2));el.querySelectorAll('.tl').forEach(e=>e.setAttribute('opacity',t%1.4<.7?1:.3));};
const light=(el,g)=>{el.querySelectorAll('.lmp').forEach(e=>{e.querySelector('.rd').setAttribute('opacity',1-g);e.querySelector('.gn').setAttribute('opacity',g);});};
"""
