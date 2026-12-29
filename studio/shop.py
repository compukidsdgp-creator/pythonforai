"""Our own drawings for the XLOOKUP video: a shop shelf that is a table, and three helpers. Robot = VLOOKUP, a team of two = INDEX-MATCH, drone = XLOOKUP."""
_sack = lambda c, d, t: f'<path d="M26 30Q60 14 94 30L102 104Q60 118 18 104z" fill="{c}"/><path d="M30 30Q60 42 90 30L86 18Q60 28 34 18z" fill="{d}"/><rect x="36" y="54" width="48" height="34" rx="8" fill="#fff"/><text x="60" y="78" text-anchor="middle" font-family="Inter" font-weight="900" font-size="17" fill="{d}">{t}</text>'
_jar = lambda c, d: f'<rect x="28" y="30" width="64" height="80" rx="16" fill="#dff0f7"/><path d="M28 56H92V94Q92 110 76 110H44Q28 110 28 94z" fill="{c}"/><rect x="32" y="14" width="56" height="20" rx="7" fill="{d}"/><rect x="36" y="42" width="7" height="50" rx="3" fill="#fff9"/>'
_box = lambda c, d, t: f'<path d="M24 28L82 20V106L24 112z" fill="{c}"/><path d="M82 20L100 32V98L82 106z" fill="{d}"/><rect x="34" y="50" width="38" height="28" rx="6" fill="#fff"/><text x="53" y="70" text-anchor="middle" font-family="Inter" font-weight="900" font-size="15" fill="{d}">{t}</text>'
_bottle = '<path d="M48 12H72V32Q92 42 92 62V104Q92 112 84 112H36Q28 112 28 104V62Q28 42 48 32z" fill="#f2b632"/><rect x="46" y="6" width="28" height="14" rx="5" fill="#c0392b"/><rect x="28" y="62" width="64" height="30" fill="#fff"/><text x="60" y="83" text-anchor="middle" font-family="Inter" font-weight="900" font-size="17" fill="#8a5a00">OIL</text>'
ICONS = {"K103": _sack("#f4efe2", "#3d7f5a", "RICE"), "K101": _sack("#e9cf9c", "#a5622a", "ATTA"), "K104": _box("#c8493c", "#8f2c25", "TEA"), "K107": _jar("#f0b429", "#b8791a"), "K112": _bottle,
         "K108": _box("#5aa9d6", "#2c6f9b", "SALT"), "K109": _jar("#ffffff", "#7a5cc0"), "K102": _jar("#c98a4b", "#7b4a22"), "K111": _jar("#e58a1f", "#8a4a10"), "K106": _box("#6a7fd6", "#3f4fa0", "WASH"), "K110": _box("#e0a24a", "#a86f1f", "BISC"), "K105": _sack("#c98a4b", "#7b4a22", "GUR")}
icon = lambda code, s=120: f'<svg viewBox="0 0 120 120" width="{s}" height="{s}" style="display:block">{ICONS[code]}</svg>'


def robot(k=1.0, cls=""):
    """The counting robot. .cnt is its display."""
    return f'''<svg class="rob {cls}" viewBox="-130 -190 260 300" width="{260 * k:.0f}" height="{300 * k:.0f}" style="position:absolute;left:{-130 * k:.0f}px;top:{-190 * k:.0f}px;overflow:visible">
<rect x="-6" y="-182" width="12" height="34" fill="#7b2d12"/><circle cx="0" cy="-184" r="13" fill="#ffd43b"/>
<g class="arm"><rect x="84" y="-34" width="70" height="20" rx="10" fill="#b8481f"/><path d="M150 -44L182 -34V-14L150 -4z" fill="#7b2d12"/></g><rect x="-122" y="-34" width="42" height="20" rx="10" fill="#b8481f"/>
<rect x="-92" y="-150" width="184" height="196" rx="40" fill="#ef6a3a"/><rect x="-92" y="10" width="184" height="36" rx="18" fill="#b8481f"/>
<rect x="-70" y="-126" width="140" height="82" rx="24" fill="#10253f"/><g class="eyes"><rect x="-44" y="-104" width="26" height="38" rx="13" fill="#7ee7ff"/><rect x="18" y="-104" width="26" height="38" rx="13" fill="#7ee7ff"/></g>
<rect x="-40" y="-32" width="80" height="56" rx="14" fill="#fff"/><text class="cnt" x="0" y="11" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="44" fill="#10253f">1</text>
<rect x="-104" y="52" width="208" height="18" rx="9" fill="#3b4a5f"/><g class="whl"><circle cx="-62" cy="82" r="22" fill="#22303f"/><path d="M-62 64V100M-80 82H-44" stroke="#8fa3b8" stroke-width="5"/></g><g class="whl"><circle cx="62" cy="82" r="22" fill="#22303f"/><path d="M62 64V100M44 82H80" stroke="#8fa3b8" stroke-width="5"/></g></svg>'''


def kid(c, d, tool, k=1.0, cls=""):
    """One of the team of two: a round helper with a cap. tool = 'lens' or 'hook'."""
    t = ('<circle cx="98" cy="-52" r="30" fill="#dff6ff55" stroke="#22303f" stroke-width="10"/><path d="M78 -30L52 -2" stroke="#22303f" stroke-width="13" stroke-linecap="round"/>' if tool == "lens" else
         '<path d="M54 0L112 -76" stroke="#7a5a34" stroke-width="11" stroke-linecap="round"/><path d="M112 -76q22 -26 40 -4q8 14 -8 22" stroke="#cfd8e2" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return f'''<svg class="kid {cls}" viewBox="-110 -140 270 260" width="{270 * k:.0f}" height="{260 * k:.0f}" style="position:absolute;left:{-110 * k:.0f}px;top:{-140 * k:.0f}px;overflow:visible"><rect x="-44" y="62" width="30" height="42" rx="13" fill="{d}"/><rect x="14" y="62" width="30" height="42" rx="13" fill="{d}"/><rect x="-72" y="-86" width="144" height="162" rx="66" fill="{c}"/><path d="M-66 -52Q-56 -112 0 -112T66 -52z" fill="{d}"/><rect x="-6" y="-60" width="98" height="16" rx="8" fill="{d}"/><circle cx="-18" cy="-20" r="9" fill="#10253f"/><circle cx="26" cy="-20" r="9" fill="#10253f"/><path d="M-14 6Q4 22 24 6" stroke="#10253f" stroke-width="7" fill="none" stroke-linecap="round"/>{t}<circle cx="54" cy="4" r="16" fill="{c}" stroke="{d}" stroke-width="6"/></svg>'''


def drone(k=1.0, cls=""):
    return f'''<svg class="drn {cls}" viewBox="-170 -90 340 180" width="{340 * k:.0f}" height="{180 * k:.0f}" style="position:absolute;left:{-170 * k:.0f}px;top:{-90 * k:.0f}px;overflow:visible"><path d="M-120 -34L-50 -6M120 -34L50 -6" stroke="#1d6f55" stroke-width="16" stroke-linecap="round"/><g class="pr"><ellipse cx="-122" cy="-48" rx="60" ry="8" fill="#dff6eecc"/></g><g class="pr"><ellipse cx="122" cy="-48" rx="60" ry="8" fill="#dff6eecc"/></g><rect x="-130" y="-48" width="16" height="22" rx="5" fill="#123f31"/><rect x="114" y="-48" width="16" height="22" rx="5" fill="#123f31"/><rect x="-78" y="-34" width="156" height="78" rx="38" fill="#37c08a"/><rect x="-54" y="-20" width="108" height="42" rx="21" fill="#10253f"/><circle cx="-20" cy="1" r="9" fill="#ffd43b"/><circle cx="20" cy="1" r="9" fill="#ffd43b"/><path d="M-26 44V62H26V44" stroke="#123f31" stroke-width="9" fill="none"/></svg>'''


CW, RH = 330, 236   # one cubby of the shelf


def wall(rows, heads=("Code", "Item", "Pack", "Buying", "Selling"), new=("Shelf", ("A1", "A2", "B1", "B2", "C1", "C2"))):
    """The price list as a wooden shelf. Columns are .col with data-c, the new one is .col.new. Cells have data-r."""
    def cell(c, r, code, p):
        body = {0: f'<div class="plq">{code}</div>', 1: f'<div style="display:flex;flex-direction:column;align-items:center">{icon(code, 128)}<b class="nm9">{p[0]}</b></div>', 2: f'<div class="pk9">{p[1]}</div>',
                3: f'<div class="prc buy">₹{p[2]}</div>', 4: f'<div class="prc sell">₹{p[3]}</div>', "n": f'<div class="pk9" style="background:#cfe8ff">{new[1][r]}</div>'}[c]
        return f'<div class="cub" data-r="{r}" style="top:{r * RH}px">{body}</div>'
    h = len(rows) * RH
    col = lambda c, name: f'<div class="col{" new" if c == "n" else ""}" data-c="{c}" style="width:{CW}px;height:{h}px"><div class="hd9{" n9" if c == "n" else ""}">{name}</div>{"".join(cell(c, r, code, p) for r, (code, *p) in enumerate(rows))}</div>'
    return col("n", new[0]) + "".join(col(c, n) for c, n in enumerate(heads))


SHOPCSS = f"""<style>
.n9{{position:absolute;transform-style:preserve-3d;font-family:Inter}}
.col{{position:absolute;top:0;background:#6d4526;box-shadow:0 0 0 12px #8f5f37,0 40px 90px #0009}}.col.new{{background:#2c5480;box-shadow:0 0 0 12px #5b93cc,0 40px 90px #0009}}
.cub{{position:absolute;left:0;width:{CW}px;height:{RH}px;display:flex;align-items:center;justify-content:center;box-shadow:inset 0 16px 34px #0008,inset 0 -14px 0 #8f5f37;padding-bottom:10px;box-sizing:border-box}}.new .cub{{box-shadow:inset 0 16px 34px #0008,inset 0 -14px 0 #5b93cc}}
.hd9{{position:absolute;left:14px;right:14px;top:-92px;height:70px;border-radius:14px;background:#fff3d6;color:#4a2c12;font:900 42px/70px 'Inter Display',Inter;text-align:center;box-shadow:0 12px 30px #0007}}.hd9.n9{{position:absolute;background:#cfe8ff;color:#123a63}}
.plq{{background:#10253f;color:#ffd43b;font:800 58px/92px JB;padding:0 26px;border-radius:16px}}.nm9{{font:800 31px/1 Inter;color:#fff3d6;margin-top:6px;white-space:nowrap}}
.pk9{{background:#fff3d6;color:#4a2c12;font:800 46px/88px Inter;border-radius:14px;padding:0 26px;white-space:nowrap}}
.prc{{font:900 70px/118px 'Inter Display',Inter;border-radius:18px;padding:0 30px;color:#fff;letter-spacing:-2px;box-shadow:0 14px 30px #0007}}.prc.buy{{background:#c0392b}}.prc.sell{{background:#1f8f56}}
.ppr{{position:absolute;background:#fffdf6;color:#22303f;border-radius:14px;box-shadow:0 40px 100px #000a;font-family:Inter;box-sizing:border-box}}
</style>"""
