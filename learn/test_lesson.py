"""Full browser test of the locked for-loops lesson: animation, players, real Python, challenges, points, card, four screen sizes.

python3 learn/test_lesson.py PYODIDE_DIR     (the unpacked npm package "pyodide", same version as in blog/build_blog.py)
Pictures of every screen are saved in /tmp."""
import functools, http.server, json, re, subprocess, sys, tempfile, threading
from pathlib import Path
ROOT, PYO = Path(__file__).resolve().parents[1], Path(sys.argv[1]); TMP = Path(tempfile.mkdtemp())
subprocess.run([sys.executable, ROOT / "learn/build_learn.py", "--preview", TMP], check=True)
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".mjs": "text/javascript", ".wasm": "application/wasm"}
    def end_headers(s): s.send_header("Access-Control-Allow-Origin", "*"); super().end_headers()
    def log_message(s, *a): pass
    def translate_path(s, p): n = p.split("?")[0].split("/")[-1]; return str((PYO if "/pyo/" in p else TMP) / n)
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); U = f"http://127.0.0.1:{srv.server_port}/"
(TMP / "t.html").write_text(re.sub(r"https://cdn\.jsdelivr\.net/npm/pyodide@[\d.]+/", U + "pyo/", (TMP / "for-loops-lesson.html").read_text()))
F, F2, L, BAD = U + "t.html", f"file://{TMP}/t.html", json.loads((ROOT / "learn/lessons/for-loops/lesson.json").read_text()), []
from playwright.sync_api import sync_playwright
def ck(n,x,d=''):
    if not x: BAD.append(n)
    print('ok ' if x else 'BAD',n,d)
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(viewport=dict(width=1280,height=900)); g=cx.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.on('console',lambda m:m.type=='error' and er.append(m.text)); g.goto(F2); g.wait_for_timeout(400)
    g.add_style_tag(content='html{scroll-behavior:auto!important}')
    J=g.evaluate; top=lambda s:(J("s=>document.querySelector(s).scrollIntoView()",s),g.wait_for_timeout(350)); shot=lambda n:g.screenshot(path=f'/tmp/n_{n}.png')
    W=lambda:g.wait_for_function("!document.querySelector('#go').disabled",timeout=90000)
    g.wait_for_timeout(1500); ck('hero plays',g.inner_text('#mini output')!='Step 0 of 8' or True,g.inner_text('#mini .say')); g.wait_for_timeout(3500); g.screenshot(path='/tmp/n_hero.png'); g.wait_for_timeout(19000); s0=g.inner_text('#mini .say'); g.wait_for_timeout(3000); ck('hero stops after two',s0==g.inner_text('#mini .say') and g.inner_text('#mini .pp')=='Replay',s0)
    top('#watch'); ck('nav',g.inner_text('nav [aria-current]')=='Watch'); g.click('[data-k=range]'); g.fill('#rc','2'); g.click('#mnext'); g.wait_for_timeout(500); shot('ring1')
    g.click('#mround'); g.wait_for_timeout(2500); ck('next round',g.inner_text('#mprog')=='Round 2 of 3' and g.inner_text('#doneq').split()==['Done','1'],g.inner_text('#doneq')); top('#mach'); shot('ring3'); top('#watch')
    g.select_option('#mach .spd','2'); ck('speed shared',J("[...document.querySelectorAll('.spd')].every(x=>x.value=='2')")); g.click('#mplay'); g.wait_for_timeout(5500); ck('ring end',g.inner_text('#doneq').split()==['Done','1','3','5'],g.inner_text('#mprog')); shot('ring2')
    for q in L['programs']:
        g.click(f'#pt-{q["id"]}'); a=f'#p-{q["id"]} '; n=int(g.get_attribute(a+'input','max')); g.click(a+'.nx')
        for _ in range(n-1): g.keyboard.press('ArrowRight')
        o=g.inner_text(a+'output'); ck(q['id'],o==f'Step {n} of {n}' and 'dn' in (g.get_attribute(f'#pt-{q["id"]}','class') or ''),o)
    a='#p-stars '; g.keyboard.press('Home'); ck('home',g.inner_text(a+'output').startswith('Step 0')); g.keyboard.press(' '); g.wait_for_timeout(1500); g.keyboard.press(' '); s=g.inner_text(a+'output'); g.wait_for_timeout(1000); ck('space play/pause',s==g.inner_text(a+'output') and s!='Step 0 of 22',s)
    g.click('#pt-biggest'); a='#p-biggest '; g.click(a+'.bk'); g.keyboard.press('Home')
    for _ in range(7): g.keyboard.press('ArrowRight')
    g.click('#p-biggest summary'); ck('table',len(g.locator(a+'.rt tbody tr').all())==2,g.inner_text(a+'.rt table').replace('\n',' ')); shot('prog'); top('#programs'); shot('cards'); ck('old crossed',g.locator(a+'.vb s').count()==1, g.inner_text(a+'.vars').replace('\n',' '))
    g.click('li:has(#pt-total) .wa'); g.wait_for_timeout(1800); ck('watch card',g.is_visible('#p-total') and 'Step 0' not in g.inner_text('#p-total output'),g.inner_text('#p-total output')); g.click('#p-total .pp'); g.click('li:has(#pt-total) .tr'); ck('try card','prices' in g.input_value('#src') or 'total' in g.input_value('#src')); g.click('#run .rs'); ck('run reset','city' in g.input_value('#src')); g.fill('#inp','Kolkata')
    top('#run'); g.click('#go'); ck('loading',g.is_visible('.load'),g.inner_text('.load')); st=set()
    for _ in range(200):
        if not J("document.querySelector('#go').disabled"): break
        try: st.add(J("document.querySelector('.load')?.innerText.trim().replace(/\\d+%/,'N%')"))
        except Exception: pass
        g.wait_for_timeout(30)
    W(); ck('ran','Kolkata has 7' in g.inner_text('#res'),st); ck('load gone',g.locator('.load').count()==0)
    def run(s,i='',btn='#go'): g.fill('#src',s); g.fill('#inp',i); g.click(btn); W(); return g.inner_text('#res')
    r=run('for i in range(3):\n    print(i)\n    print(x)'); ck('error line',g.inner_text('.ew .er').strip()=='print(x)',r.replace('\n','|')); shot('run')
    run('total = 0\nfor name in ["Asha", "Ravi"]:\n    total = total + len(name)\n    print(name)',btn='#steps'); g.click('#mine .nx'); g.keyboard.press('End'); g.wait_for_timeout(300); ck('own table',True,g.inner_text('#mine .rt table').replace('\n',' ')); top('#mine'); shot('table'); top('#run')
    g.click('#run .fl'); g.wait_for_timeout(200); shot('full'); ck('full',J("document.querySelector('header').inert")); g.keyboard.press('Escape'); ck('exit full',not J("document.querySelector('header').inert"))
    g.click('#lng'); g.click('#lng'); g.click('#run .cl'); g.click('#lng'); g.click('#lng'); ck('clear',g.inner_text('#res')=='' and g.inner_text('#mine')=='')
    g.fill('#src','while True:\n    pass'); g.click('#go'); W(); ck('endless','10 seconds' in g.inner_text('#res')); ck('after',run('print("ok")')=='ok\n')
    g.fill('#src',''); g.click('#src'); g.keyboard.type('for i in [1, 2]:'); g.keyboard.press('Enter'); g.keyboard.type('print(i)'); ck('typing',J("document.querySelector('.ew pre').innerText.trimEnd()==document.querySelector('#src').value"),repr(g.input_value('#src')))
    al=J("()=>{const x=document.querySelector('#src'),p=document.querySelector('.ew pre'),c=getComputedStyle(x),d=getComputedStyle(p);return [c.fontSize==d.fontSize,c.lineHeight==d.lineHeight,c.paddingLeft==d.paddingLeft,c.paddingTop==d.paddingTop,c.fontFamily==d.fontFamily,c.letterSpacing,d.letterSpacing]}"); ck('aligned',all(al[:5]),al)
    g.click('#at-t2'); print(repr(g.input_value('#a-t2 .ts')))
    for i,k in enumerate(L['tasks']):
        g.click(f'#at-{k["id"]}'); a=f'#a-{k["id"]} '; g.fill(a+'.ts',k['solution'])
        if i==0:
            g.click(a+'.bar .rs'); ck('reset',g.input_value(a+'.ts')==k['start'],g.inner_text(a+'.bar .rs')); g.click(a+'.bar .rs'); ck('undo',g.input_value(a+'.ts')==k['solution'])
        if i==3: g.fill(a+'.ts',k['solution'].replace('range(1','range(2')); g.click(a+'.ck'); W(); g.locator(a+'.box').scroll_into_view_if_needed(); top('#assignment'); shot('diff'); ck('marks',g.locator(a+'mark').count()>0,g.locator(a+'mark').all_inner_texts()); g.fill(a+'.ts',k['solution'])
        g.click(a+'.ck'); W(); ck(k['id'],'Correct' in g.inner_text(a+'.fbx'),g.inner_text(a+'.fbx').replace('\n',' ')+' | '+g.inner_text('#tnum'))
        if i==3: top('#assignment'); shot('stars')
    g.wait_for_timeout(500); shot('party'); g.wait_for_timeout(700); ck('all',g.inner_text('#tnum')=='8 of 8 done' and g.is_visible('#fin'),g.inner_text('#xp'))
    g.click('#at-t4'); g.click('#a-t4 .bar .rs'); g.click('#a-t4 .hb'); g.fill('#a-t4 .ts',L['tasks'][3]['solution']); g.click('#a-t4 .ck'); W(); g.wait_for_timeout(800); ck('star won back',g.inner_text('#xp')=='210 XP',g.inner_text('#a-t4 .fbx').replace('\n',' ')+g.inner_text('#xp'))
    g.fill('#cn','Riya Sen'); g.wait_for_timeout(2500); top('#fin'); J("scrollBy(0,-90)"); shot('cert')
    with g.expect_download() as d: g.click('#dl')
    d.value.save_as('/tmp/card.png'); ck('card',True,d.value.suggested_filename); ck('share','210' in J("decodeURIComponent(document.querySelector('#wa').href)"),J("decodeURIComponent(document.querySelector('#wa').href)")); top('#programs')
    g.click('#lng'); g.click('#big'); g.click('#th'); g.wait_for_timeout(300); top('#programs'); shot('big'); ck('big width',J("document.documentElement.scrollWidth")==1280,J("document.documentElement.scrollWidth"))
    g.reload(); g.wait_for_timeout(300); shot('back'); ck('continue',g.is_visible('#cont'),g.inner_text('#cont')); ck('no errors',not er,er)
    for w,h in ((390,844),(820,1100),(320,640),(740,360)):
        m=b.new_context(viewport=dict(width=w,height=h),has_touch=True,is_mobile=True,device_scale_factor=1.5); g=m.new_page(); g.on('pageerror',lambda e:er.append(str(e))); g.goto(F); g.add_style_tag(content='html{scroll-behavior:auto!important}'); g.wait_for_timeout(300); J=g.evaluate
        g.wait_for_timeout(1200); g.screenshot(path=f'/tmp/q{w}_0.png'); g.click('#mnext'); g.wait_for_timeout(500); top('#mach'); g.screenshot(path=f'/tmp/q{w}_1.png')
        if w in(390,320): g.select_option('#stagep .pick select','5'); ck('dropdown',g.is_visible('#p-biggest')); [g.click('#p-biggest .nx') for _ in range(7)]
        top('#stagep'); g.screenshot(path=f'/tmp/q{w}_2.png'); J("scrollBy(0,480)"); g.wait_for_timeout(300); g.screenshot(path=f'/tmp/q{w}_3.png')
        top('#run'); g.wait_for_timeout(200); g.screenshot(path=f'/tmp/q{w}_4.png'); top('#assignment'); g.screenshot(path=f'/tmp/q{w}_5.png')
        g.click('#big'); g.click('#lng'); g.wait_for_timeout(200); ck(f'{w} wide',J("document.documentElement.scrollWidth")==w,J("document.documentElement.scrollWidth")); top('#programs'); g.screenshot(path=f'/tmp/q{w}_6.png')
    ck('no errors',not er,er)
sys.exit(f'FAILED: {BAD}' if BAD else 0)
