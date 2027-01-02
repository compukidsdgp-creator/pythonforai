import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/"blog/posts/claude-github-automation/post.json"
tl=json.load(open(R/'studio/build/pfa_claude_cronjob/timeline.json')); spec={s['id']:s for s in json.load(open(R/'studio/specs/pfa_claude_cronjob.json'))['scenes']}
ch=[[0,spec['hook']['label']]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
d=json.load(open(P)); st=lambda n,a,b,t,x:dict(file=n,lines=[a,b],title=t,text=x)
d.update(title="Claude GitHub automation: a Python night watch on time",h1="A night watch for your websites, and a bell that is on time",
dek="Type 20 lines of Python. They look at your websites every morning and say only what is new. Claude writes the file for GitHub, and cron-job.org rings on time. Every tool is free.",
description="Claude GitHub automation for beginners, free: 20 lines of Python watch your websites, GitHub runs them, and cron-job.org rings on time. With real delay numbers.",
card="20 lines of Python watch your websites while you sleep, and say only what is new.",thumb_alt="Thumbnail: Python checks your website while you sleep. Free: Claude and GitHub",
stack=["Claude","Python","GitHub Actions","cron-job.org"],level="For beginners. You type every line, the steps are explained. No account at the beginning: three practice websites are in the kit.",project="projects/night-shift/build_it",
files=[f"steps/step{n}.py" for n in("1_one","2_list","3_words","4_no_answer","5_news")]+["night.yml","ring.py","prompts.txt"],
steps=[st("step1_one.py","page =","print","1. Ask for one website","<code>requests.get</code> asks for the page and waits at most 20 seconds. The number 200 means: a page came."),
st("step2_list.py","for site","print","2. The whole list","Every line of <code>sites.csv</code> is one website: a name, the address, and words that are only on this page."),
st("step3_words.py","fine =","print","3. Read the page, not only the number","Our practice shop was for sale, and the number still said 200. So we look for the words, too."),
st("step4_no_answer.py","try:","fine = False","4. Go on when one is silent","A website without any answer stops the program, and the next ones are never looked at. <code>try</code> and <code>except</code> repair that."),
st("step5_news.py","for name in bad","memory.write_text","5. Say only what is new","<code>before</code> holds the problems of yesterday. Only a new name becomes a message. Then today becomes yesterday."),
st("night.yml","workflow_dispatch:","timeout-minutes","6. The bell on GitHub","Claude wrote this file, the prompt is in the kit. <code>workflow_dispatch</code> is the button. <code>ring.py</code> and cron-job.org press it from outside.")],
chapters=ch,run_lead="Three websites and four mornings. Change what happens, then see on which morning the phone rings. Nothing to install.",
setup='''<li><b>Get the kit</b><a href="files/claude-github-automation.zip">Download the ZIP</a> (small, only this project) and extract it. You need VS Code and Python 3.9 or newer.</li>
<li><b>Get ready</b>Double-click <code>start_here.bat</code>. On Mac and Linux: <code>sh start_here.sh</code>.</li>
<li><b>Start the practice internet</b>In VS Code: File, Open Folder, <code>build_it</code>. Then open a second terminal with the plus sign.<div class="cmd"><span>python practice_web.py</span><button>Copy</button></div></li>
<li><b>Type a step</b>Make a new file <code>my_watch.py</code>, type the step, and run it in the second terminal. Break a website with the buttons.<div class="cmd"><span>python my_watch.py</span><button>Copy</button></div></li>
<li><b>Check it</b>Six invented mornings. 6 of 7 means right, 7 of 7 means that you solved the challenge too.<div class="cmd"><span>python check_me.py</span><button>Copy</button></div></li>
<li><b>GitHub and the bell</b>Every click is in <code>READ_ME_FIRST.txt</code>: the repository, the file <code>night.yml</code>, the small token, and cron-job.org.<div class="cmd"><span>python ring.py you/your-repo</span><button>Copy</button></div></li>''',
know="<div><h3>What does it cost?</h3><p>Nothing for this project. GitHub Actions is free for public repositories, and private ones get a number of free minutes each month. Claude’s free chat has a usage limit. cron-job.org is free.</p></div><div><h3>Why not GitHub’s own clock?</h3><p>Five daily jobs of ours, 26 December to 2 January: every run was 4 to 9 hours late. Yours can be faster.</p></div><div><h3>401, 403, 404 or 422?</h3><p>401: the token is wrong or old. 403: it has no “Actions: Read and write”. 404: a wrong name, or no access. 422: no <code>workflow_dispatch</code>, or a branch that is not main.</p></div><div><h3>A message is no proof</h3><p>Open the page yourself first. Some hosting firms refuse a computer of GitHub for a while. It happened to us in the first run.</p></div><div><h3>Is the token safe there?</h3><p>It lies at another website. So it may do only one thing in one repository, and it has an end date. Lost? Delete it on GitHub at once.</p></div>",
github="The kit, the file of every step, the practice internet, the checker and its tests. The larger version with certificates and a report is there, too.",
turn="Let the night watch bring good news, too: this website is fine again.",share="20 lines of Python watch my websites while I sleep: ",
needs="VS Code and Python 3.9+. Later free accounts at GitHub and cron-job.org",seconds=round(tl['scenes'][-1]['end']))
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
