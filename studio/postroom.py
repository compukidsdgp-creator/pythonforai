"""Our own drawings for the "AI in Excel" video: a post office at night. An owl (the AI) reads the letters, a brass counting machine (Excel) adds.
Every letter is one expense of the practice sheet, every pigeonhole is one head."""

HOLES = ["Travel", "Food", "Stationery", "Phone and internet", "Repairs", "Courier", "Check"]
POS = [(-540, -250), (-180, -250), (180, -250), (540, -250), (-540, 60), (-180, 60), (180, 60)]          # the middle of each hole; the 8th place is the clock


def owl(k=1.0, cls=""):
    """The night postmaster. JS: owlLife(el, t, mode)."""
    feathers = "".join(f'<path d="M{-49 - (r + 1) % 2 * 17 + c * 35} {40 + r * 34}q14 20 28 0" stroke="#d9b48a" stroke-width="6" fill="none" stroke-linecap="round"/>' for r in range(4) for c in range(3 + (r + 1) % 2))
    eye = lambda x: f'<circle cx="{x}" cy="-62" r="52" fill="#f7e7cd"/><circle cx="{x}" cy="-62" r="34" fill="#ffb52e"/><g class="pu"><circle cx="{x}" cy="-62" r="19" fill="#1c1206"/><circle cx="{x + 7}" cy="-70" r="6" fill="#fff"/></g><rect class="lid" x="{x - 54}" y="-118" width="108" height="0" fill="#8a5a33"/><circle cx="{x}" cy="-62" r="54" fill="none" stroke="#d9a441" stroke-width="9"/>'
    return f'''<svg class="owl {cls}" viewBox="-220 -270 440 520" width="{440 * k:.0f}" height="{520 * k:.0f}" style="position:absolute;left:{-220 * k:.0f}px;top:{-270 * k:.0f}px;overflow:visible">
<path d="M-60 214q-8 26-34 28M-46 214q0 26-10 30M46 214q0 26 10 30M60 214q8 26 34 28" stroke="#e39a2f" stroke-width="12" fill="none" stroke-linecap="round"/>
<g class="wL"><path d="M-104 -6C-176 40-178 140-124 194C-96 160-84 90-88 10z" fill="#6e4526"/><path d="M-128 60q-20 50 0 104M-110 50q-14 50 2 100" stroke="#54331a" stroke-width="6" fill="none"/></g><g class="wR"><path d="M104 -6C176 40 178 140 124 194C96 160 84 90 88 10z" fill="#6e4526"/><path d="M128 60q20 50 0 104M110 50q14 50-2 100" stroke="#54331a" stroke-width="6" fill="none"/></g>
<path d="M-112 0C-128 120-90 222 0 222S128 120 112 0z" fill="#8a5a33"/><path d="M-72 24C-88 120-56 204 0 204S88 120 72 24z" fill="#f0d9b5"/>{feathers}
<g class="hd"><path d="M-120 -30C-132 -110-112 -164-104 -196C-84 -176-60 -164-40 -160H40C60 -164 84 -176 104 -196C112 -164 132 -110 120 -30C110 26 56 40 0 40S-110 26-120 -30z" fill="#8a5a33"/>
{eye(-50)}{eye(50)}<path d="M-6 -66Q0 -72 6 -66" stroke="#d9a441" stroke-width="9" fill="none"/><path d="M-15 -36H15L0 2z" fill="#f0a030"/>
<path d="M-96 -148Q-92 -222 0 -226T96 -148Q0 -178-96 -148z" fill="#1f4f8f"/><path d="M-104 -146Q0 -186 104 -146L112 -128Q0 -170-112 -128z" fill="#143863"/><circle cx="0" cy="-192" r="17" fill="#ffd43b"/><path d="M-9 -197h18v11h-18z" fill="#fff"/><path d="M-9 -197l9 7l9 -7" stroke="#b8860b" stroke-width="2.5" fill="none"/></g></svg>'''


def letter(text="", w=300, stamp="#e2574c", cls="", size=27):
    """An envelope with one expense note on it."""
    h = int(w * .56)
    return f'<div class="env {cls}" style="width:{w}px;height:{h}px;margin-left:{-w // 2}px;margin-top:{-h // 2}px"><svg width="{w}" height="{h}" style="position:absolute;inset:0"><path d="M0 0L{w / 2} {h * .44:.0f}L{w} 0" stroke="#d8c39a" stroke-width="3" fill="none"/><rect x="{w - 50}" y="12" width="36" height="42" rx="3" fill="{stamp}"/><path d="M{w - 44} 40l10-14 7 9 5-5" stroke="#fff" stroke-width="2.5" fill="none"/></svg><span style="font-size:{size}px">{text}</span></div>'


def machine(k=1.0, digits=5, label="EXCEL"):
    """The counting machine. JS writes into .dg and moves .lev."""
    wins = "".join(f'<div class="dw"><b class="dg">0</b></div>' for _ in range(digits))
    keys = "".join(f'<i style="background:{"#ffd43b" if i in (4, 14) else "#fff8e6"}"></i>' for i in range(15))
    return f'''<div class="mach" style="transform:scale({k})"><div class="lever"><div class="lev"><u></u></div></div><div class="mb"><div class="ml">{label}</div><div class="mw"><em>₹</em>{wins}</div><div class="mky">{keys}</div></div><div class="mf"></div></div>'''


def rack():
    """The wall with the pigeonholes. Origin = its middle."""
    out = '<div style="position:absolute;left:-760px;top:-440px;width:1520px;height:700px;border-radius:26px;background:repeating-linear-gradient(90deg,#6b4021 0 150px,#744726 150px 300px);box-shadow:0 40px 120px #000a,inset 0 0 0 14px #54311a"></div>'
    for i, (n, (x, y)) in enumerate(zip(HOLES, POS)):
        out += f'<div class="hole" data-i="{i}" style="left:{x - 165}px;top:{y - 138}px;{"box-shadow:inset 0 26px 50px #000c,0 0 0 6px #ffd43b;" if n == "Check" else ""}"><div class="in"></div><b style="{"background:#ffd43b" if n == "Check" else ""}">{n.replace("Phone and internet", "Phone, internet")}</b></div>'
    return out + '<div style="position:absolute;left:445px;top:-35px;width:190px;height:190px;border-radius:50%;background:#fff8e6;box-shadow:0 0 0 16px #d9a441,0 20px 50px #0009"><i class="hm" style="position:absolute;left:92px;top:22px;width:7px;height:74px;background:#22304a;transform-origin:50% 100%"></i><i class="hh" style="position:absolute;left:91px;top:46px;width:9px;height:50px;background:#22304a;transform-origin:50% 100%"></i><i style="position:absolute;left:86px;top:86px;width:18px;height:18px;border-radius:50%;background:#e2574c"></i></div>'


def room():
    """Wall, window with the moon, lamp light and the counter."""
    stars = "".join(f'<i style="position:absolute;left:{(i * 97) % 400}px;top:{(i * 61) % 420}px;width:5px;height:5px;border-radius:50%;background:#fff;opacity:.8"></i>' for i in range(16))
    win = lambda x: f'<div style="position:absolute;left:{x}px;top:360px;width:420px;height:560px;border-radius:210px 210px 14px 14px;overflow:hidden;background:linear-gradient(#0d1b45,#25408a);box-shadow:0 0 0 22px #3d2413">{stars}<i style="position:absolute;left:230px;top:110px;width:104px;height:104px;border-radius:50%;background:#fff3c4;box-shadow:0 0 70px #fff3c4"></i><i style="position:absolute;left:204px;top:0;width:12px;height:560px;background:#3d2413"></i><i style="position:absolute;left:0;top:300px;width:420px;height:12px;background:#3d2413"></i></div>'
    return f'''<div class="p10" style="transform:translate3d(1600px,-1500px,-520px)">{win(0)}</div>
<div class="p10" style="transform:translate3d(0,0,-460px)">{rack()}</div>
<div class="p10" style="transform:translate3d(-2600px,421px,-522px)"><div style="position:absolute;width:5200px;height:1400px;background:#824f27"></div></div>{"".join(f'<div class="p10" style="transform:translate3d({-2600 + k * 650}px,420px,-520px) rotateX(80deg);transform-origin:0 0"><div style="position:absolute;width:652px;height:900px;background:repeating-linear-gradient(90deg,#8a5529 0 163px,#7d4b23 163px 326px)"></div></div><div class="p10" style="transform:translate3d({-2600 + k * 650}px,575px,352px)"><div style="position:absolute;width:652px;height:760px;background:linear-gradient(#5c3519,#3a1f0d);border-top:26px solid #a5682f"></div></div>' for k in range(8))}'''


POSTCSS = """<style>.p10{position:absolute;transform-style:preserve-3d;font-family:Inter}
.env{position:absolute;background:#fdf3dc;border-radius:8px;box-shadow:0 14px 34px #0007;color:#3a2a16}.env span{position:absolute;left:18px;right:16px;bottom:12px;font:700 27px/1.18 Inter;letter-spacing:-.02em}
.hole{position:absolute;width:330px;height:276px;border-radius:12px;background:linear-gradient(#24120a,#3a2010);box-shadow:inset 0 26px 50px #000c}.hole b{position:absolute;left:18px;right:18px;bottom:-4px;height:46px;border-radius:9px;background:#e7c069;color:#2d1a0a;font:800 28px/46px Inter;text-align:center;letter-spacing:-.02em;white-space:nowrap}.hole .in{position:absolute;left:26px;right:26px;bottom:44px;height:190px}.hole .in i{position:absolute;bottom:0;width:26px;border-radius:3px 3px 0 0;background:#fdf3dc;box-shadow:2px 0 4px #0008}
.mach{position:absolute;left:-330px;top:-380px;width:660px;height:760px;transform-origin:50% 100%}.mb{position:absolute;inset:0 40px 60px 0;border-radius:120px 120px 30px 30px;background:linear-gradient(100deg,#b98526,#f3cf72 32%,#d9a441 60%,#8d6015);box-shadow:0 40px 90px #0009,inset 0 0 0 10px #a5741f}.mf{position:absolute;left:-26px;right:14px;bottom:0;height:74px;border-radius:18px;background:linear-gradient(#5c3519,#3a1f0d)}
.ml{position:absolute;left:0;right:0;top:44px;text-align:center;font:900 62px 'Inter Display',Inter;letter-spacing:6px;color:#4a2f08}.mw{position:absolute;left:44px;right:44px;top:142px;height:168px;border-radius:20px;background:#1c1206;display:flex;gap:8px;padding:18px 16px;box-shadow:inset 0 8px 24px #000}.mw em{font:800 70px/132px Inter;color:#ffd43b;font-style:normal;width:58px;text-align:center}.dw{flex:1;border-radius:9px;background:linear-gradient(#cfc4ab,#fff8e6 40%,#fff8e6 60%,#cfc4ab);text-align:center;overflow:hidden}.dw b{display:block;font:800 104px/132px JB;color:#22180a}
.mky{position:absolute;left:70px;right:70px;top:352px;display:grid;grid-template-columns:repeat(5,1fr);gap:20px 24px}.mky i{height:72px;border-radius:50%;box-shadow:0 9px 0 #7a5212,0 14px 20px #0006}
.lever{position:absolute;right:-26px;top:210px;width:60px;height:60px;border-radius:50%;background:#8d6015}.lev{position:absolute;left:22px;top:-170px;width:16px;height:200px;background:#c9c9d3;border-radius:8px;transform-origin:50% 100%}.lev u{position:absolute;left:-22px;top:-30px;width:60px;height:60px;border-radius:50%;background:#e2574c}
.bub{position:absolute;border-radius:36px;background:#fff;color:#10253f;font:800 54px/1.25 'Noto Sans Devanagari',Inter;padding:30px 44px;box-shadow:0 30px 80px #000a;white-space:nowrap}.bub small{display:block;font:600 34px/1.3 Inter;color:#5a6b85;margin-top:8px}.bub.j{background:#10253f;color:#fff;box-shadow:0 0 0 5px #58c17c,0 30px 80px #000a}.bub.j small{color:#a9bdd8}
.hi{font-family:'Noto Sans Devanagari',Inter}</style>"""

POSTJS = r"""
// mode: read = head follows the letter, count = confused, proud = still, look = blinks
function owlLife(el,t,mode){el.querySelectorAll('.owl').forEach((o,i)=>{const m=typeof mode==='string'?mode:'look',b=((t+i*1.3)%3.7),lid=b<.16?Math.sin(b/.16*Math.PI):0,a=m==='read'?Math.sin(t*3.1)*8:m==='count'?Math.sin(t*1.9)*15:Math.sin(t*.9)*4,px=m==='read'?Math.sin(t*6.2)*9:m==='count'?Math.sin(t*9)*10:Math.sin(t*.8)*5;
 o.querySelector('.hd').setAttribute('transform',`rotate(${a} 0 20)`);o.querySelectorAll('.pu').forEach(p=>p.setAttribute('transform',`translate(${px} ${m==='read'?9:0})`));o.querySelectorAll('.lid').forEach(l=>l.setAttribute('height',lid*112));
 const w=m==='read'?16+14*Math.sin(t*6):m==='count'?10+10*Math.sin(t*8):4+4*Math.sin(t*2);o.querySelector('.wL').setAttribute('transform',`rotate(${w} -100 10)`);o.querySelector('.wR').setAttribute('transform',`rotate(${-w} 100 10)`);});}
function show(m,n,roll,t){const d=[...m.querySelectorAll('.dg')],s=String(Math.max(0,Math.round(n))).padStart(d.length,'0');d.forEach((x,i)=>{x.textContent=roll?String(Math.floor((t*17+i*3.7)%10)):s[i];x.style.opacity=!roll&&Number(s.slice(0,i+1))===0?.25:1;});}
"""
