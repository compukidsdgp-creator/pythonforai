import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/"blog/posts/free-website-claude-github-pages/post.json"
tl=json.load(open(R/'studio/build/pfa_free_website/timeline.json')); spec={s['id']:s for s in json.load(open(R/'studio/specs/pfa_free_website.json'))['scenes']}
ch=[[0,spec['hook']['label']]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
d=json.load(open(P))
d.update(name="Free website",title="Free website with HTML, Claude AI and GitHub Pages",h1="A free website in one evening",
dek="Type 18 lines of HTML. One line gives the page its look, one line makes it move, and GitHub Pages puts it online, free. The example is a website that you tune like an old radio.",
description="Make a free website: type 18 lines of HTML, let Claude AI write the look, find out why a picture disappears online, and publish with GitHub Pages.",
card="Type 18 lines, turn the dial, and put your own website online, free.",thumb_alt="Free website thumbnail: a web page that looks like an old radio, and the words free website",
category="Projects",tech="AI and web",stack=["HTML","CSS","JavaScript","Claude","GitHub Pages"],level="For beginners. You type every line of the page yourself.",project="projects/evening-website/build_it",
files=["steps/step1_first_page.html","steps/step2_my_facts.html","steps/step3_the_look.html","steps/step4_it_moves.html","steps/step5_a_photo.html","steps/step6_repaired.html","serve.py","prompts.txt"],
steps=[
dict(file="step1_first_page.html",lines=["<!DOCTYPE","<p>I repair"],title="1. The first page",text="Five lines for the browser, then the first two that people see. The viewport line makes the page fit a phone."),
dict(file="step2_my_facts.html",lines=['<section id="me">',"</section>"],title="2. Your facts",text="One section for each thing about you: a short name, a heading and a sentence. Tara is invented, so put in your own facts."),
dict(file="step3_the_look.html",lines=["<link","<link"],title="3. The look, in one line",text="The words stay as they are. radio.css brings the colours and the font."),
dict(file="step4_it_moves.html",lines=["<script","<script"],title="4. The dial",text="The last line, below all sections, because the script counts the sections and makes a station for each one."),
dict(file="step5_a_photo.html",lines=["<img","<img"],title="5. A picture, and a mistake",text="It works on a Windows laptop. But the file is called Radio.JPG, and the page asks for radio.jpg."),
dict(file="serve.py",lines=["if part not in names","The file is called"],title="Why it disappears online",text="This small server answers like GitHub: it compares the names letter by letter, and it tells you the real name of the file."),
dict(file="step6_repaired.html",lines=["<img","<img"],title="6. The repair",text="Write the name exactly as the file has it. The picture is back, and it will also be there on GitHub.")],
chapters=ch,run_lead="A pretend folder and the links in a page. Find out which pictures break on GitHub. Nothing to install.",
setup='''<li><b>Get the kit</b><a href="files/free-website-claude-github-pages.zip">Download the ZIP</a> (small, only this project) and extract it. You need VS Code, and Python 3.9 or newer for the two small helpers.</li>
<li><b>Open the folder</b>In VS Code: File, Open Folder, <code>build_it</code>. In the folder <code>my_site</code> make a new file, <code>index.html</code>.</li>
<li><b>Type a step</b>Save it with Ctrl+S and open the file with a double click. After every change: save, then F5 in the browser.</li>
<li><b>See it as GitHub shows it</b>Then open <code>http://localhost:8000</code>. Mac and Linux: <code>python3</code>. Stop it with Ctrl+C.<div class="cmd"><span>python serve.py</span><button>Copy</button></div></li>
<li><b>Check it</b>It looks at every link and searches for private things. 6 of 7 means ready, 7 of 7 means that you solved the challenge too.<div class="cmd"><span>python check_me.py</span><button>Copy</button></div></li>
<li><b>Make a repository</b>On GitHub, make a free account, then a new <b>public</b> repository. Name it <code>your-username.github.io</code>, all small letters.</li>
<li><b>Upload</b>Drag in all files from <b>inside</b> <code>my_site</code>, not the folder. Press “Commit changes”.</li>
<li><b>Switch on Pages</b>“Settings”, “Pages”, Source: <b>Deploy from a branch</b>, Branch: <b>main</b>, folder <b>/ (root)</b>, “Save”. Then open <code>https://your-username.github.io</code>. It can take up to 10 minutes.</li>''',
github="The kit, the file of every step, the two helpers and their tests, under the MIT licence.",
turn="Pick one thing from your work or hobby, a tape, a book, a spice box, and give your website that look. Then share its address.",share="I made my own website in one evening, free: ",
needs="VS Code, a browser, Python 3.9+ for the two helpers, a GitHub account for the last part",seconds=round(tl['scenes'][-1]['end']))
k=d['know']
for a,b in ((" Ours is 37 KB."," Ours is smaller than 120 KB."),("The website, the check and its tests on Windows and Linux. The GitHub steps come from GitHub’s documentation.","We typed the whole page on a Windows computer and opened it on an Android 14 emulator on 1 January 2027. The GitHub steps come from GitHub’s documentation."),("We made ours with Claude.","We made our look and our dial with Claude.")):
    if a in k: k=k.replace(a,b)
d['know']=k
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
