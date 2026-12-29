# Version-2 scenes for the Python for AI sample: 3D brand intro, cinematic run-through, GitHub, GitHub Secrets.
# Exec'd by make_tpl.py (uses its helpers: g, typed, editor, prog, ch, room, TG, HERE).
import json as _json

ICON_DIR = HERE / "assets" / "icons"
_COL = _json.loads((ICON_DIR / "colors.json").read_text())


def icon(slug, size=64, color=None):
    svg = (ICON_DIR / f"{slug}.svg").read_text()
    c = "#" + (color or _COL[slug])
    return svg.replace("<svg ", f'<svg width="{size}" height="{size}" fill="{c}" ', 1)


TOOLS = [("python", "Python"), ("github", "GitHub"), ("githubactions", "Automation"), ("streamlit", "Streamlit"),
         ("googlegemini", "Gen AI APIs"), ("opencv", "Computer vision"), ("pandas", "Data analysis"), ("telegram", "Bots & alerts")]

V2CSS = """<style>
.intro{background:radial-gradient(1100px 700px at 50% 45%,#0f2a5c 0%,#081226 55%,#040810 100%);z-index:20}
.warp{position:absolute;left:960px;top:500px;width:0;height:0}
.warp i{position:absolute;left:0;top:-1px;height:2px;width:160px;transform-origin:0 50%;background:linear-gradient(90deg,transparent,#7fd0ff);border-radius:2px}
.st3{position:absolute;inset:0;perspective:1300px;perspective-origin:50% 44%}
.w3{position:absolute;left:960px;top:470px;width:0;height:0;transform-style:preserve-3d}
.lg{position:absolute;left:-240px;top:-240px;width:480px;height:480px;transform-style:preserve-3d}
.lg img{position:absolute;inset:0;width:100%;height:100%}
.sweep{position:absolute;inset:0;-webkit-mask-image:url(../../assets/brand/logo_v2.png);-webkit-mask-size:100% 100%;
  background:linear-gradient(105deg,transparent 35%,#ffffffcc 50%,transparent 65%);background-size:300% 100%;mix-blend-mode:screen}
.halo{position:absolute;left:-330px;top:-330px;width:660px;height:660px;border-radius:50%;
  background:radial-gradient(circle,#2f8cff55 0%,#1b5bd822 40%,transparent 70%)}
.ringc{position:absolute;left:-300px;top:-300px;width:600px;height:600px;border-radius:50%;
  background:conic-gradient(from 0deg,transparent 0 60%,#58c7ff 75%,#ffd43b 82%,transparent 90%);
  -webkit-mask:radial-gradient(circle,transparent 292px,#000 294px,#000 298px,transparent 300px)}
.tile{position:absolute;left:-62px;top:-62px;width:124px;height:124px;border-radius:30px;background:#ffffff;
  display:flex;align-items:center;justify-content:center;box-shadow:0 18px 40px #0008,inset 0 0 0 2px #ffffff}
.tile b{position:absolute;top:136px;left:50%;transform:translateX(-50%);white-space:nowrap;font:700 24px Inter;color:#e8f1ff;text-shadow:0 2px 10px #000a}
.wm{position:absolute;left:0;right:0;top:860px;text-align:center;font:900 92px 'Inter Display',Inter;letter-spacing:-3px;color:#fff}
.wm span{display:inline-block}
.wm em{font-style:normal;color:#ffd43b}
.tgl2{position:absolute;left:0;right:0;top:975px;text-align:center;font:600 30px Inter;color:#9fc3ff;letter-spacing:1px}
.flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}
/* cinematic */
.cine{position:absolute;inset:0;background:radial-gradient(1200px 800px at 50% 40%,#0d1f42 0%,#060c19 70%);opacity:0}
.cine .st3{perspective:1100px;perspective-origin:50% 42%}
.cine .w3{top:560px}
.floor{position:absolute;left:-1200px;top:-1600px;width:6400px;height:3200px;transform:translate3d(0,300px,-300px) rotateX(90deg);
  background-image:linear-gradient(#3d7dff22 2px,transparent 2px),linear-gradient(90deg,#3d7dff22 2px,transparent 2px);background-size:160px 160px;
  -webkit-mask-image:radial-gradient(ellipse at 50% 50%,#000 30%,transparent 72%)}
.floor svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.node{position:absolute;border-radius:28px;background:linear-gradient(160deg,#16305acc,#0b1832ee);box-shadow:0 0 0 2px #4f8dff55,0 40px 90px #000a;
  color:#eaf2ff;overflow:hidden}
.node .nt{position:absolute;left:24px;top:18px;font:700 22px Inter;color:#9fc3ff;letter-spacing:.5px}
.node .nt b{color:#ffd43b;margin-right:10px}
.orb{position:absolute;left:-24px;top:-24px;width:48px;height:48px;border-radius:50%;
  background:radial-gradient(circle,#fff 0%,#ffe680 30%,#ffb300 55%,transparent 72%);box-shadow:0 0 50px 18px #ffc83d88}
.ghost{position:absolute;left:-14px;top:-14px;width:28px;height:28px;border-radius:50%;background:radial-gradient(circle,#ffd96acc,transparent 70%)}
.bars i{position:absolute;left:0;right:0;height:0;background:#000;z-index:30}
.capt{position:absolute;left:80px;bottom:28px;z-index:31;font:700 30px Inter;color:#fff;opacity:0;display:flex;gap:16px;align-items:center}
.capt b{font:800 22px JB;color:#13213a;background:#ffd43b;border-radius:8px;padding:4px 10px}
.grain{position:absolute;inset:-50px;z-index:29;opacity:.07;pointer-events:none;mix-blend-mode:overlay}
.vig{position:absolute;inset:0;z-index:28;background:radial-gradient(ellipse at 50% 50%,transparent 55%,#000a 100%);pointer-events:none}
.scan{position:absolute;left:0;right:0;height:6px;background:linear-gradient(90deg,transparent,#5dffb0,transparent);box-shadow:0 0 24px 6px #5dffb088;opacity:0}
.lock{position:absolute;border:5px solid #ef4444;opacity:0}
.lockl{position:absolute;background:#ef4444;color:#fff;font:700 22px JB;padding:2px 10px;opacity:0}
.wifi{position:absolute;left:50%;top:52%;width:0;height:0}
.wifi i{position:absolute;border:6px solid #58c7ff;border-color:#58c7ff transparent transparent transparent;border-radius:50%}
.gh{position:absolute;background:#0d1117;color:#e6edf3;border-radius:16px;box-shadow:0 30px 70px #00000080,inset 0 0 0 2px #30363d;overflow:hidden;font-family:Inter}
.gh .hd{height:60px;background:#161b22;display:flex;align-items:center;gap:14px;padding:0 22px;font:600 22px Inter;border-bottom:1px solid #30363d}
.gh .row{display:flex;justify-content:space-between;padding:13px 24px;border-bottom:1px solid #21262d;font:500 21px JB;color:#c9d1d9}
.gh .row span:last-child{color:#7d8590;font-family:Inter}
.gh .btn{display:inline-block;background:#238636;color:#fff;font:700 21px Inter;border-radius:8px;padding:10px 18px}
.crumb{font:600 24px Inter;color:#c9d1d9}
.crumb b{color:#58a6ff}
</style>"""

# ---------------- 3D brand intro (silent scene, music + sound design) ----------------
import random as _r
_r.seed(11)
warp = "".join(f'<i data-a="{_r.uniform(0, 360):.1f}" data-v="{_r.uniform(700, 1500):.0f}" data-o="{_r.uniform(0, 0.6):.2f}"></i>' for _ in range(90))
layers = "".join(f'<img src="../../assets/brand/logo_v2.png" data-z="{-k * 2.2:.1f}" style="filter:brightness({0.35 + 0.65 * (k == 0)})">'
                 for k in range(12, -1, -1))
tiles = "".join(f'<div class="tile" data-i="{i}">{icon(sl, 66)}<b>{name}</b></div>' for i, (sl, name) in enumerate(TOOLS))
word = "".join(f'<span>{c if c != " " else "&nbsp;"}</span>' for c in "Python for ") + "".join(f'<span><em>{c}</em></span>' for c in "AI")
INTRO = f'''<section class="scene intro" data-scene="intro">{V2CSS}
<div class="warp" data-live="warp">{warp}</div>
<div class="st3"><div class="w3" data-live="intro"><div class="halo"></div><div class="ringc"></div>
<div class="lg">{layers}<div class="sweep"></div></div>{tiles}</div></div>
<div class="wm">{word}</div><div class="tgl2">BUILD IT · AUTOMATE IT · SHIP IT</div><div class="flash"></div>
</section>'''

# ---------------- cinematic run-through ----------------
NODES = {"cam": (0, 0, 0), "wifi": (950, -40, -620), "yolo": (1900, 0, 0), "tg": (2850, -120, -650), "you": (3800, 0, 0)}
NODES_JS = _json.dumps(NODES)


def node(key, w, h, inner, title):
    x, y, z = NODES[key]
    return (f'<div class="node" data-node="{key}" style="left:{-w // 2}px;top:{-h // 2}px;width:{w}px;height:{h}px;'
            f'transform:translate3d({x}px,{y}px,{z}px)"><div class="nt">{title}</div>{inner}</div>')


fl_pts = " ".join(f"{x + 1200},{z + 1600}" for x, y, z in NODES.values())   # floor svg coords (floor offset)
_r.seed(5)
grain_dots = "".join(f'<circle cx="{_r.uniform(0, 512):.0f}" cy="{_r.uniform(0, 512):.0f}" r="{_r.uniform(0.6, 1.6):.1f}" fill="#fff" opacity="{_r.uniform(.2, 1):.2f}"/>' for _ in range(900))
WORLD = f'''<div class="cine" data-live="cine"><div class="st3"><div class="w3">
<div class="floor"><svg viewBox="0 0 6400 3200"><polyline points="{fl_pts}" fill="none" stroke="#3d7dff55" stroke-width="10" stroke-dasharray="30 26"/>
<polyline class="prog" points="{fl_pts}" fill="none" stroke="#ffd43b" stroke-width="12" stroke-linecap="round" stroke-dasharray="6000" stroke-dashoffset="6000"/></svg></div>
{node("cam", 440, 600, f'<div style="position:absolute;left:30px;right:30px;top:70px;bottom:30px;border-radius:30px;overflow:hidden;box-shadow:0 0 0 8px #0b1424">{room(box=False)}</div>', "<b>01</b>CAMERA")}
{node("wifi", 460, 400, '<div class="wifi">' + "".join(f'<i style="left:{-r}px;top:{-r}px;width:{2*r}px;height:{2*r}px" data-k="{k}"></i>' for k, r in enumerate((40, 85, 130))) + '</div><div style="position:absolute;bottom:28px;width:100%;text-align:center;font:800 34px Inter">Home Wi-Fi</div>', "<b>02</b>STREAM")}
{node("yolo", 720, 520, f'<div class="scr2" style="position:absolute;left:30px;right:30px;top:70px;height:340px;border-radius:14px;overflow:hidden;background:#000">{room(box=False)}<div class="scan"></div><div class="lock" style="left:248px;top:72px;width:170px;height:330px"></div><div class="lockl" style="left:248px;top:38px">person 0.87</div></div><div style="position:absolute;left:30px;bottom:26px;font:700 28px JB;color:#5dffb0">YOLO26 · class 0 → person</div>', "<b>03</b>DETECT")}
{node("tg", 480, 420, f'<div style="position:absolute;left:0;right:0;top:90px;display:flex;justify-content:center">{icon("telegram", 170)}</div><div style="position:absolute;bottom:30px;width:100%;text-align:center;font:800 32px Inter">Telegram servers<br><span style="font:600 24px JB;color:#9fc3ff">sendPhoto ✓</span></div>', "<b>04</b>SEND")}
{node("you", 420, 640, f'<div style="position:absolute;left:24px;right:24px;top:64px;bottom:24px;border-radius:34px;background:linear-gradient(170deg,#294b7a,#162a48)"><div style="position:absolute;top:40px;width:100%;text-align:center;font:300 84px Inter">9:41</div><div class="notif nn" style="top:190px;padding:12px;opacity:0"><div class="hd" style="font-size:15px"><div class="tg">{TG}</div>Person Alert Bot · now</div><div class="t" style="font-size:20px">🚨 Person detected (1)</div><div class="ph" style="height:170px">{room()}</div></div></div>', "<b>05</b>ALERT")}
<div class="orb"></div>{"".join('<div class="ghost"></div>' for _ in range(7))}
</div></div><div class="vig"></div>
<svg class="grain" width="2020" height="1180"><defs><pattern id="gr" width="512" height="512" patternUnits="userSpaceOnUse">{grain_dots}</pattern></defs><rect class="grr" width="2020" height="1180" fill="url(#gr)"/></svg>
<div class="bars"><i class="bt" style="top:0"></i><i class="bb" style="bottom:0"></i></div>
<div class="capt"><b>01</b><span>Capture — the phone camera sees someone</span></div></div>'''

DEMO = f'''<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("RUN IT", "Let's run it — and look inside")}
<div class="win term" style="left:80px;top:290px;width:820px;height:250px" {g(0, until=1)}><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal</span></div>
<div class="body" style="font-size:27px"><span class="cl"><span class="ps">$</span> </span><span class="cl" {typed(0, w="स्ट्रीमलिट रन", n=20)} style="margin-top:-1.55em;margin-left:40px">streamlit run app.py</span><span class="cl mut" {g(0, w="डैशबोर्ड")}>Local URL: http://localhost:8501</span></div></div>
<div class="win stapp" style="left:960px;top:290px;width:880px;height:420px" {g(0, w="डैशबोर्ड", fx="pop", until=1)}><div class="bar" style="background:#e9ecf1;color:#555"><i></i><i></i><i></i><span class="nm" style="color:#555">localhost:8501</span></div><div class="in" style="padding:20px 34px">
<h1 style="font-size:36px">📷 Person Alert</h1><div class="stlab">Camera URL (IP Webcam app)</div><div class="stbox" style="font-size:19px"><span class="cl" {typed(0, w="यूआरएल", n=29)}>http://192.168.1.5:8080/video</span></div>
<div class="tgl" style="margin-top:22px"><div class="sw"></div><div class="sw on" style="position:absolute" {g(0, w="स्टार्ट वॉचिंग", fx="pop")}></div>Start watching</div></div></div>
{WORLD}</section>'''

# ---------------- Part 5: GitHub ----------------
REPO = f'''<section class="scene" data-scene="repo">{prog(5, (1, 2, 3, 4))}{ch("PART 5", "Put it on GitHub")}
{editor(70, 270, 640, 300, ".gitignore", [(".streamlit/secrets.toml", typed(1, w="सीक्रेट्स डॉट टॉमल", n=24)), ("__pycache__/", typed(1, 1.5, n=12)), ("*.pt", typed(1, 2.2, n=4))])}
<div class="tag r" style="left:90px;top:600px;font-size:26px" {g(1, w="टोकन", fx="pop")}>🔒 your token never leaves your laptop</div>
<div class="win term" style="left:70px;top:680px;width:900px;height:370px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal</span></div>
<div class="body" style="font-size:25px;line-height:1.5"><span class="cl" {typed(2, w="गिट इनिट", n=10)}><span class="ps">$</span> git init</span><span class="cl" {typed(2, w="गिट ऐड", n=12)}><span class="ps">$</span> git add .</span><span class="cl" {typed(2, w="गिट कमिट", n=34)}><span class="ps">$</span> git commit -m "Person alert v1"</span><span class="cl" {typed(2, w="गिट पुश", n=52)}><span class="ps">$</span> git remote add origin …/person-alert.git</span><span class="cl" {typed(2, w="गिट पुश", n=26)} data-d="1.2"><span class="ps">$</span> git push -u origin main</span></div></div>
<div class="gh" style="left:1020px;top:270px;width:830px;height:560px" {g(2, w="रिपॉज़िटरी तैयार", fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} you / <b>person-alert</b><span style="margin-left:auto;font:600 18px Inter;color:#7d8590">Public</span></div>
''' + "".join(f'<div class="row"><span>{n}</span><span>Person alert v1</span></div>' for n in [".github/workflows", ".streamlit/secrets.toml.example", "tests", ".gitignore", "README.md", "alert.py", "app.py", "detector.py", "requirements.txt"]) + f'''</div>
<div class="tag g" style="left:1040px;top:850px;font-size:26px" {g(2, w="कहीं नहीं", fx="pop")}>✓ no secrets.toml in the repo</div>
<div class="win term" style="left:1020px;top:910px;width:830px;height:150px" {g(3, fx="pop")}><div class="body" style="font-size:22px;line-height:1.45;padding:14px 24px"><span class="cl" {typed(3, w="गिट क्लोन", n=40)}><span class="ps">$</span> git clone …/person-alert.git</span><span class="cl" {typed(3, w="रिक्वायरमेंट्स", n=34)}><span class="ps">$</span> pip install -r requirements.txt</span><span class="cl" {typed(3, w="स्ट्रीमलिट रन", n=22)}><span class="ps">$</span> streamlit run app.py</span></div></div>
</section>'''

# ---------------- GitHub Secrets + Action ----------------
yaml = [("on:", typed(3, w="पुश होते ही", n=3)), ("  push:", typed(3, w="पुश होते ही", n=7)), ("    branches: [main]", typed(3, w="पुश होते ही", n=20)),
        ("steps:", typed(3, w="पाइथन इंस्टॉल", n=6)), ("  - uses: actions/setup-python@v5", typed(3, w="पाइथन इंस्टॉल", n=33)),
        ("  - run: pip install -r requirements.txt pytest", typed(3, w="पाइथन इंस्टॉल", n=47)), ("  - run: pytest -q", typed(3, w="पाइटेस्ट", n=18)),
        ("  - name: Tell me on Telegram", typed(3, w="सीक्रेट्स से", n=29)), ("    env:", typed(3, w="सीक्रेट्स से", n=8)),
        ("      BOT_TOKEN: ${{ secrets.BOT_TOKEN }}", typed(3, w="टोकन लेकर", n=40)), ("      CHAT_ID: ${{ secrets.CHAT_ID }}", typed(3, w="टोकन लेकर", n=36)),
        ("    run: curl …/sendMessage", typed(3, w="मैसेज भेजता", n=27))]


def yhi(line):
    import html as _h
    t = _h.escape(line)
    t = t.replace("${{ secrets.", '<span class="bi">${{ secrets.').replace(" }}", ' }}</span>')
    if ":" in t and not t.strip().startswith("-"):
        k, v = t.split(":", 1)
        t = f'<span class="kw">{k}</span>:{v}'
    return t


ycode = "".join(f'<span class="cl" {a}>{yhi(c)}</span>' for c, a in yaml)
flow = [("git push", "github", "e6edf3", "आप"), ("Actions: tests", "githubactions", None, "टेस्ट चलाएगा"), ("Tests pass ✓", None, None, "पास होने"), ("Telegram message", "telegram", None, "टेलीग्राम पर मैसेज")]
GHSEC = f'''<section class="scene" data-scene="ghsecrets">{prog(5, (1, 2, 3, 4))}{ch("PRO STEP", "GitHub Secrets + automatic tests")}
''' + "".join(f'<div class="bx" style="left:{90 + i * 450}px;top:280px;width:380px;height:150px;flex-direction:row;gap:16px" {g(0, w=w, fx="pop", until=1)}>{icon(ic, 52, col) if ic else ""}{t}</div>' for i, (t, ic, col, w) in enumerate(flow)) + f'''
<svg class="arr" {g(0, until=1)}>{"".join(f'<path d="M{472 + i * 450} 355H{536 + i * 450}" stroke="#ffd43b" stroke-width="5" marker-end="url(#ah2)"/>' for i in range(3))}<defs><marker id="ah2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#ffd43b"/></marker></defs></svg>
<div class="gh" style="left:90px;top:280px;width:900px;height:620px" {g(1, fx="pop", until=3)}><div class="hd">{icon("github", 34, "e6edf3")} you / person-alert <span style="margin-left:24px;color:#e6edf3;border-bottom:3px solid #f78166;padding:16px 0">⚙ Settings</span></div>
<div style="display:flex"><div style="width:300px;padding:20px;border-right:1px solid #30363d;font:500 21px Inter;color:#c9d1d9;line-height:2.1">General<br>Branches<br>Actions<br><span {g(1, w="सीक्रेट्स एंड", fx="pulse")} style="display:inline-block;background:#1f6feb33;border-radius:8px;padding:0 10px;color:#58a6ff">🔒 Secrets and variables</span><br><span style="padding-left:30px" {g(1, w="ऐक्शन्स")}>↳ Actions</span></div>
<div style="flex:1;padding:24px 28px"><div class="crumb" {g(1, w="ऐक्शन्स")}>Actions secrets</div>
<div style="margin-top:20px" {g(2, fx="pop")}><span class="btn" {g(2, w="न्यू रिपॉज़िटरी सीक्रेट", fx="pulse")}>New repository secret</span></div>
<div style="margin-top:22px;font:600 20px Inter;color:#7d8590" {g(2, w="बॉट टोकन")}>Name</div><div class="stbox" style="background:#0d1117;color:#e6edf3;box-shadow:inset 0 0 0 2px #30363d" {g(2, w="बॉट टोकन")}>BOT_TOKEN</div>
<div style="margin-top:14px;font:600 20px Inter;color:#7d8590" {g(2, w="चैट आईडी")}>Secret</div><div class="stbox" style="background:#0d1117;color:#e6edf3;box-shadow:inset 0 0 0 2px #30363d" {g(2, w="चैट आईडी")}>••••••••••••••••••••</div>
</div></div></div>
<div class="gh" style="left:1040px;top:280px;width:800px;height:250px" {g(2, w="सेव होने", fx="pop", until=3)}><div class="hd">Repository secrets</div>
<div class="row"><span>🔒 BOT_TOKEN</span><span>Updated now</span></div><div class="row"><span>🔒 CHAT_ID</span><span>Updated now</span></div></div>
<div class="tag" style="left:1040px;top:560px;font-size:26px" {g(2, w="दोबारा नहीं", fx="pop", until=3)}>Values are hidden — even from you</div>
<div class="win ed" style="left:90px;top:270px;width:1060px;height:600px" {g(3, fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">.github/workflows/check.yml</span></div><div class="body"><div class="code" style="padding-left:30px">{ycode}</div></div></div>
<div class="gh" style="left:1200px;top:270px;width:650px;height:230px" {g(4, fx="pop")}><div class="hd">{icon("githubactions", 30)} Actions</div>
<div class="row" style="font-family:Inter"><span><span style="color:#3fb950">✓</span> Test and notify</span><span>main</span></div><div class="row" style="font-family:Inter"><span><span style="color:#3fb950">✓</span> 3 tests passed</span><span>pytest</span></div></div>
<div class="notif small" style="left:1200px;top:560px;width:650px" {g(4, w="फ़ोन पर", fx="pop")}><div class="hd"><div class="tg">{TG}</div>Person Alert Bot · now</div><div class="t" style="font-size:22px">✅ Person Alert: tests passed, new version is live</div></div>
</section>'''

LIVEJS = """
(function(){
const cl=(x)=>Math.max(0,Math.min(1,x)), eo=(x)=>1-Math.pow(1-cl(x),3), ex=(x)=>{x=cl(x);return x>=1?1:1-Math.pow(2,-10*x)},
 io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}, sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c1=1.4,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
window.LIVE={
 warp(el,t,s){ t=t/0.75*(s&&s.dur<3.5?4.65/s.dur:1); el.querySelectorAll('i').forEach(i=>{const a=+i.dataset.a,v=+i.dataset.v,o=+i.dataset.o;
   const k=t*1.0+o; const r=Math.pow(k,1.6)*v*0.55; const len=40+k*260;
   i.style.transform=`rotate(${a}deg) translateX(${r}px)`; i.style.width=len+'px';
   i.style.opacity=(cl(t/0.3)*(1-sm(0.9,1.9,t))).toFixed(3);});},
 intro(w,t,s){ t=t/0.75*(s&&s.dur<3.5?4.65/s.dur:1); const sec=w.closest('section');
   // camera: slow dolly-in for the whole shot, fast push at the end
   const push=io(sm(4.75,5.6,t)); const tilt=-4+2*Math.sin(t*0.6);
   w.style.transform=`translateZ(${-260+t*36+push*900}px) rotateX(${tilt}deg)`;
   const lg=w.querySelector('.lg'); const a=ex(sm(0.55,2.15,t));
   const ry=-82*(1-a)+5*Math.sin((t-2)*1.3)*cl(t-2.1); const sc=0.55+0.45*back(sm(0.55,2.1,t));
   lg.style.transform=`rotateY(${ry}deg) scale(${sc})`; lg.style.opacity=cl((t-0.5)/0.35);
   lg.querySelectorAll('img').forEach(im=>{im.style.transform=`translateZ(${im.dataset.z}px)`});
   const sw=lg.querySelector('.sweep'); sw.style.backgroundPosition=`${(1-io(sm(2.05,3.0,t)))*150+(-50)}% 0`; sw.style.opacity=cl(sm(2.0,2.2,t))*(1-sm(2.9,3.1,t));
   const halo=w.querySelector('.halo'); halo.style.opacity=(cl((t-1.6)/0.5)*(0.8+0.2*Math.sin(t*3))).toFixed(3); halo.style.transform=`translateZ(-60px) scale(${0.8+0.4*eo(sm(1.9,2.6,t))})`;
   const rg=w.querySelector('.ringc'); rg.style.transform=`translateZ(-40px) rotate(${t*140}deg)`; rg.style.opacity=cl((t-2.0)/0.4)*0.9;
   const tl=[...w.querySelectorAll('.tile')], N=tl.length;
   tl.forEach((e,i)=>{ const appear=eo(sm(2.35+i*0.09,2.95+i*0.09,t)); const th=(i/N)*Math.PI*2+t*0.55-1.2;
     const R=640*(0.55+0.45*appear); const x=Math.cos(th)*R, z=Math.sin(th)*R*0.9, y=Math.sin(th)*120-50;
     e.style.transform=`translate3d(${x}px,${y}px,${z}px) scale(${0.5+0.5*appear})`;
     e.style.opacity=(appear*(z>0?1:0.35+0.65*(1+z/600))).toFixed(3); e.querySelector('b').style.opacity=cl((z+60)/200).toFixed(2);});
   sec.querySelectorAll('.wm span').forEach((s,i)=>{const p=eo(sm(3.05+i*0.045,3.55+i*0.045,t)); s.style.opacity=p; s.style.transform=`translateY(${(1-p)*60}px)`;});
   const tg=sec.querySelector('.tgl2'); const pt=eo(sm(3.7,4.2,t)); tg.style.opacity=pt; tg.style.letterSpacing=(1+8*(1-pt))+'px';
   const fade=1-sm(4.9,5.5,t); sec.querySelector('.wm').style.opacity=fade; tg.style.opacity=pt*fade;
   sec.querySelector('.flash').style.opacity=(0.28*Math.max(0,1-Math.abs(t-2.08)/0.14)+0.9*sm(5.3,5.6,t)).toFixed(3);
 },
 cine(el,t,s){ const N=""" + NODES_JS + """;
   const st=s.steps, L=s.lens, a=st[1];
   const on=sm(a-0.3,a+0.5,t); el.style.opacity=on;
   el.querySelectorAll('.bars i').forEach(b=>b.style.height=(118*io(sm(a-0.2,a+0.8,t)))+'px');
   const P=(k,d,yaw,pitch)=>({x:N[k][0],y:N[k][1],z:N[k][2],d,yaw,pitch});
   const K=[[a-0.4,P('cam',760,24,-8)],[a+0.7,P('cam',420,14,-5)],[a+L[1]*0.5,P('wifi',520,-12,-7)],[st[2]-0.2,P('yolo',560,10,-5)],
            [st[2]+L[2]*0.55,P('yolo',250,0,-2)],[st[3]+0.2,P('yolo',520,-8,-5)],[st[3]+L[3]*0.6,P('tg',460,-14,-7)],
            [st[4]+0.2,P('you',560,12,-5)],[st[4]+L[4]+0.4,P('you',300,0,-2)]];
   let c=K[0][1];
   for(let i=0;i<K.length-1;i++){ if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];
      c={};for(const k of ['x','y','z','d','yaw','pitch'])c[k]=A[k]+(B[k]-A[k])*u;break;} if(t>=K[K.length-1][0])c=K[K.length-1][1];}
   const w=el.querySelector('.w3'); const sway=Math.sin(t*0.7)*1.2;
   w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+sway*0.4}deg) rotateY(${c.yaw+sway}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;
   el.querySelectorAll('.node').forEach(n=>{const p=N[n.dataset.node];const dist=Math.hypot(p[0]-c.x,p[2]-c.z);n.style.filter=`blur(${Math.min(7,Math.max(0,dist-300)/180).toFixed(2)}px)`;});
   // packet path
   const seg=(A,B,u)=>{const p=N[A],q=N[B];return [p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u-Math.sin(Math.PI*u)*180,p[2]+(q[2]-p[2])*u+90];};
   const pos=(tt)=>{ if(tt<a+0.5)return null;
     if(tt<st[2]-0.2){const u=io(sm(a+0.5,st[2]-0.2,tt)); return u<0.5?seg('cam','wifi',u*2):seg('wifi','yolo',u*2-1);}
     if(tt<st[3]+0.3)return seg('yolo','yolo',0);
     if(tt<st[4])return seg('yolo','tg',io(sm(st[3]+0.3,st[3]+L[3]*0.75,tt)));
     return seg('tg','you',io(sm(st[4]+0.1,st[4]+1.0,tt))); };
   const orb=el.querySelector('.orb'); const o=pos(t);
   const hide=(t>st[2]-0.2&&t<st[3]+0.3)||(t>st[4]+1.05);
   if(o&&!hide){orb.style.opacity=1;orb.style.transform=`translate3d(${o[0]}px,${o[1]}px,${o[2]}px)`;}else orb.style.opacity=0;
   el.querySelectorAll('.ghost').forEach((g,i)=>{const q=pos(t-(i+1)*0.045); if(q&&!hide){g.style.opacity=(0.6-i*0.08).toFixed(2);g.style.transform=`translate3d(${q[0]}px,${q[1]}px,${q[2]}px)`}else g.style.opacity=0;});
   // floor progress line
   const prog=(t<a+0.5)?0:t<st[2]?0.5*io(sm(a+0.5,st[2]-0.2,t)):t<st[3]+0.3?0.5:t<st[4]?0.5+0.25*io(sm(st[3]+0.3,st[3]+L[3]*0.75,t)):0.75+0.25*io(sm(st[4]+0.1,st[4]+1.0,t));
   el.querySelector('.floor .prog').style.strokeDashoffset=(6000*(1-prog)).toFixed(0);
   // wifi pulse
   el.querySelectorAll('.wifi i').forEach(i=>{const k=+i.dataset.k;i.style.opacity=(0.25+0.75*Math.max(0,Math.sin(t*5-k*0.9))).toFixed(2)});
   // detection
   const yn=el.querySelector('[data-node=yolo]'); const sc=sm(st[2]+0.3,st[2]+L[2]*0.55,t);
   const scan=yn.querySelector('.scan'); scan.style.opacity=(sc>0&&sc<1)?1:0; scan.style.top=(sc*330)+'px';
   const lk=eo(sm(st[2]+L[2]*0.55,st[2]+L[2]*0.55+0.5,t)); const lock=yn.querySelector('.lock');
   lock.style.opacity=lk; lock.style.transform=`scale(${1.6-0.6*lk})`; yn.querySelector('.lockl').style.opacity=sm(st[2]+L[2]*0.55+0.35,st[2]+L[2]*0.55+0.6,t);
   // phone alert
   const nn=el.querySelector('.nn'); const pa=back(sm(st[4]+1.0,st[4]+1.45,t)); nn.style.opacity=cl(sm(st[4]+1.0,st[4]+1.2,t)); nn.style.transform=`translateY(${(1-pa)*-80}px)`;
   // captions
   const caps=[['01','Capture — the phone camera sees someone'],['02','Stream — the frame travels over your Wi-Fi'],['03','Detect — YOLO finds the person'],['04','Send — the photo goes to Telegram'],['05','Alert — it lands on your phone']];
   let ci=t<a+L[1]*0.45?0:t<st[2]?1:t<st[3]?2:t<st[4]?3:4; const cap=el.querySelector('.capt');
   cap.querySelector('b').textContent=caps[ci][0]; cap.querySelector('span').textContent=caps[ci][1];
   const since=t-[a,a+L[1]*0.45,st[2],st[3],st[4]][ci]; cap.style.opacity=on*cl(since/0.4); cap.style.transform=`translateX(${(1-eo(since/0.5))*-30}px)`;
   const fr=Math.floor(t*25); el.querySelector('.grr').setAttribute('transform',`translate(${-(fr*137)%512} ${-(fr*91)%512})`);
 }};
})();
"""

# ---------------- 3D cold-open montage (hook) ----------------
HOOK_CSS = """<style>
.hk{position:absolute;inset:0;background:radial-gradient(1300px 800px at 50% 40%,#11285a 0%,#070e1f 70%);overflow:hidden}
.hk .st3{perspective:1250px;perspective-origin:50% 46%}
.hk .w3{top:520px}
.rm{position:absolute;left:-600px;top:-375px;width:1200px;height:750px;border-radius:26px;overflow:hidden;box-shadow:0 0 0 3px #4f8dff55,0 60px 120px #000c}
.rm svg{width:100%;height:100%;display:block}
.hud{position:absolute;inset:0;pointer-events:none}
.hud .rec{position:absolute;left:28px;top:24px;font:700 26px JB;color:#fff;text-shadow:0 2px 6px #000}
.hud .rec i{display:inline-block;width:16px;height:16px;border-radius:50%;background:#ef4444;margin-right:10px;vertical-align:1px}
.hud .clk{position:absolute;right:28px;top:24px;font:700 26px JB;color:#fff;text-shadow:0 2px 6px #000}
.hud .grid{position:absolute;inset:0;background-image:linear-gradient(#5dffb033 1px,transparent 1px),linear-gradient(90deg,#5dffb033 1px,transparent 1px);background-size:75px 75px;opacity:0}
.hud .scan{position:absolute;left:0;right:0;height:8px;background:linear-gradient(90deg,transparent,#5dffb0,transparent);box-shadow:0 0 30px 10px #5dffb088;opacity:0}
.hud .lk{position:absolute;left:574px;top:180px;width:255px;height:570px;opacity:0}
.hud .lk b{position:absolute;width:46px;height:46px;border:7px solid #ef4444}
.hud .lk .c1{left:0;top:0;border-right:0;border-bottom:0}.hud .lk .c2{right:0;top:0;border-left:0;border-bottom:0}
.hud .lk .c3{left:0;bottom:0;border-right:0;border-top:0}.hud .lk .c4{right:0;bottom:0;border-left:0;border-top:0}
.hud .lk .fr{position:absolute;inset:0;border:3px solid #ef4444aa}
.hud .lkl{position:absolute;left:574px;top:132px;background:#ef4444;color:#fff;font:800 30px JB;padding:4px 14px;opacity:0}
.hud .tagy{position:absolute;left:28px;bottom:24px;font:700 24px JB;color:#5dffb0;opacity:0}
.ph3{position:absolute;left:-200px;top:-400px;width:400px;height:800px;border-radius:58px;background:#0b1424;padding:15px;box-shadow:0 0 0 3px #2b3d5c,0 60px 120px #000c}
.ph3 .scr{position:relative;width:100%;height:100%;border-radius:44px;overflow:hidden;background:linear-gradient(170deg,#294b7a,#162a48 60%,#101d33)}
.db3{position:absolute;left:-460px;top:-300px;width:920px;height:600px}
.hcap{position:absolute;left:80px;bottom:56px;z-index:31;font:700 30px Inter;color:#fff;display:flex;gap:16px;align-items:center;opacity:0}
.hcap b{font:800 22px JB;color:#13213a;background:#ffd43b;border-radius:8px;padding:4px 10px}
.hchips{position:absolute;left:0;right:0;bottom:70px;display:flex;justify-content:center;gap:28px;z-index:31}
.hchips .chip{position:relative;opacity:0}
</style>"""

RX, RY, RZ = 0, 0, 0
PX, PY, PZ, PROT = 1550, -10, -380, -20
DX, DY, DZ, DROT = -1500, 0, -320, 20
HOOK = f'''<section class="scene" data-scene="hook">{V2CSS}{HOOK_CSS}
<div class="hk" data-live="hook"><div class="st3"><div class="w3">
<div class="floor" style="transform:translate3d(0,420px,-300px) rotateX(90deg);left:-3200px;top:-1600px"></div>
<div class="rm" style="transform:translate3d({RX}px,{RY}px,{RZ}px)">{room(box=False, pid='class="ppl"')}
<div class="hud"><div class="grid"></div><div class="scan"></div><div class="rec"><i></i>LIVE · CAM 01</div><div class="clk">09:41:05 PM</div>
<div class="lk"><div class="fr"></div><b class="c1"></b><b class="c2"></b><b class="c3"></b><b class="c4"></b></div><div class="lkl">person 0.87</div>
<div class="tagy">YOLO26 · class 0 → person</div></div></div>
<div class="ph3" style="transform:translate3d({PX}px,{PY}px,{PZ}px) rotateY({PROT}deg)"><div class="scr"><div class="notch"></div>
<div style="position:absolute;top:56px;width:100%;text-align:center;font:500 22px Inter;color:#c8d6ea">Thursday, 24 December</div>
<div style="position:absolute;top:84px;width:100%;text-align:center;font:300 100px Inter;letter-spacing:-3px">9:41</div>
<div class="notif hn" style="top:250px;opacity:0"><div class="hd"><div class="tg">{TG}</div>Person Alert Bot · now</div>
<div class="t">🚨 Person detected (1)</div><div class="b">24 Dec, 09:41:07 PM</div><div class="ph">{room()}</div></div></div></div>
<div class="db3" style="transform:translate3d({DX}px,{DY}px,{DZ}px) rotateY({DROT}deg)"><div class="win stapp" style="left:0;top:0;width:920px;height:600px">
<div class="bar" style="background:#e9ecf1;color:#555"><i></i><i></i><i></i><span class="nm" style="color:#555">localhost:8501</span></div><div class="in" style="padding:18px 34px">
<h1 style="font-size:36px">📷 Person Alert</h1><div class="view" style="height:290px">{room()}</div>
<div class="logl hl3" style="margin-top:16px">09:41:07 PM — 1 person(s) — alert sent ✅</div></div></div></div>
</div></div><div class="vig"></div>
<svg class="grain" width="2020" height="1180"><defs><pattern id="gr2" width="512" height="512" patternUnits="userSpaceOnUse">{grain_dots}</pattern></defs><rect class="grr" width="2020" height="1180" fill="url(#gr2)"/></svg>
<div class="hcap"><b>01</b><span>Someone walks in</span></div>
<div class="hchips"><div class="chip"><span class="ic">📱</span>An old Android phone</div><div class="chip y"><span class="ic">🐍</span>A little Python</div><div class="chip"><span class="ic">{TG}</span>A free Telegram bot</div></div>
</div></section>'''

LIVEJS += """
window.LIVE.hook=function(el,t,s){
 const cl=(x)=>Math.max(0,Math.min(1,x)),sm=(a,b,x)=>cl((x-a)/(b-a)),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},eo=(x)=>1-Math.pow(1-cl(x),3);
 const back=(x)=>{x=cl(x);const c1=1.5,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
 const st=s.steps,L=s.lens, s1=st[1], tA=2.6, tB=st[0]+L[0]+0.25, tC=s1+2.3, tD=s1+4.3;
 const R={x:""" + str(RX) + """,y:""" + str(RY) + """,z:""" + str(RZ) + """}, P={x:""" + str(PX) + """,y:""" + str(PY) + """,z:""" + str(PZ) + """}, D={x:""" + str(DX) + """,y:""" + str(DY) + """,z:""" + str(DZ) + """};
 const K=[[0,{x:R.x+120,y:R.y-20,z:R.z,d:1250,yaw:14,pitch:-7}],[tA,{x:R.x+60,y:R.y,z:R.z,d:980,yaw:6,pitch:-5}],
   [tA+1.2,{x:R.x+105,y:R.y+60,z:R.z,d:560,yaw:0,pitch:-2}],[tB,{x:R.x+105,y:R.y+60,z:R.z,d:520,yaw:-2,pitch:-2}],
   [tB+0.9,{x:P.x,y:P.y-60,z:P.z,d:560,yaw:-14,pitch:-4}],[tC,{x:P.x,y:P.y-60,z:P.z,d:520,yaw:-10,pitch:-3}],
   [tC+0.9,{x:D.x,y:D.y,z:D.z,d:640,yaw:14,pitch:-4}],[tD,{x:D.x,y:D.y,z:D.z,d:600,yaw:10,pitch:-4}],
   [tD+1.4,{x:0,y:-20,z:-200,d:2500,yaw:0,pitch:-9}],[s.dur+1,{x:0,y:-20,z:-200,d:2700,yaw:0,pitch:-9}]];
 let c=K[0][1];
 for(let i=0;i<K.length-1;i++){ if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;break;}}
 const sway=Math.sin(t*0.8)*0.8;
 el.querySelector('.w3').style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+sway*0.3}deg) rotateY(${c.yaw+sway}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;
 el.querySelector('.ph3').style.opacity=sm(tB-0.2,tB+0.4,t).toFixed(2); el.querySelector('.db3').style.opacity=sm(tC-0.2,tC+0.4,t).toFixed(2);
 // motion blur on the fast moves
 const fast=Math.max(Math.max(0,1-Math.abs(t-(tB+0.45))/0.45),Math.max(0,1-Math.abs(t-(tC+0.45))/0.45),Math.max(0,1-Math.abs(t-(tD+0.7))/0.7)*0.6);
 el.querySelector('.st3').style.filter=`blur(${(fast*5).toFixed(2)}px)`;
 // person walks in from the doorway
 const walk=eo(sm(0.6,2.4,t)); const ppl=el.querySelectorAll('.rm svg .ppl');
 ppl.forEach(p=>p.setAttribute('transform',`translate(${(1-walk)*175} 0)`)); ppl.forEach(p=>p.setAttribute('opacity',cl(t/0.5)));
 // detection
 const scanU=sm(2.5,3.7,t); const sc=el.querySelector('.rm .scan'); sc.style.opacity=(scanU>0&&scanU<1)?1:0; sc.style.top=(scanU*750)+'px';
 el.querySelector('.rm .grid').style.opacity=(0.9*sm(2.4,2.7,t)*(1-sm(3.9,4.4,t))).toFixed(2);
 const lk=back(sm(3.6,4.1,t)); const box=el.querySelector('.rm .lk'); box.style.opacity=cl(sm(3.6,3.75,t)); box.style.transform=`scale(${1.7-0.7*lk})`;
 el.querySelector('.rm .lkl').style.opacity=sm(3.95,4.15,t); el.querySelector('.rm .tagy').style.opacity=sm(4.1,4.4,t);
 el.querySelector('.rm .rec i').style.opacity=(Math.floor(t*2)%2)?0.25:1;
 const sec=5+Math.floor(t*0.5); el.querySelector('.rm .clk').textContent=`09:41:${String(Math.min(sec,9)).padStart(2,'0')} PM`;
 // phone alert
 const pa=back(sm(tB+0.95,tB+1.4,t)); const hn=el.querySelector('.hn'); hn.style.opacity=cl(sm(tB+0.95,tB+1.1,t)); hn.style.transform=`translateY(${(1-pa)*-90}px) scale(${0.92+0.08*pa})`;
 // dashboard log pulse
 const lp=sm(tC+1.1,tC+1.4,t); el.querySelector('.hl3').style.boxShadow=`0 0 0 ${4*lp*(1-sm(tC+1.8,tC+2.4,t))}px #58c17c`;
 // captions per shot
 const caps=[['01','Someone walks in'],['02','YOLO detects the person'],['03','The photo arrives on Telegram'],['04','Logged on your dashboard']];
 const ci=t<2.5?0:t<tB+0.6?1:t<tC+0.6?2:3; const starts=[0.3,2.5,tB+0.6,tC+0.6];
 const cap=el.querySelector('.hcap'); cap.querySelector('b').textContent=caps[ci][0]; cap.querySelector('span').textContent=caps[ci][1];
 const since=t-starts[ci]; cap.style.opacity=(cl(since/0.35)*(1-sm(tD+0.6,tD+1.0,t))).toFixed(2); cap.style.transform=`translateX(${(1-eo(since/0.5))*-30}px)`;
 // chips on the wide shot
 el.querySelectorAll('.hchips .chip').forEach((ch,i)=>{const at=Math.max(tD+1.2+i*0.35, s1+L[1]*[0.35,0.55,0.8][i]); const p=back(sm(at,at+0.45,t)); ch.style.opacity=cl(sm(at,at+0.2,t)); ch.style.transform=`translateY(${(1-p)*40}px)`;});
 const fr=Math.floor(t*25); el.querySelector('.grr').setAttribute('transform',`translate(${-(fr*137)%512} ${-(fr*91)%512})`);
};
"""
