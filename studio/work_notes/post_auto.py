import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/"blog/posts/morning-excel-report/post.json"
tl=json.load(open(R/'studio/build/pfa_excel_auto/timeline.json')); spec={s['id']:s for s in json.load(open(R/'studio/specs/pfa_excel_auto.json'))['scenes']}
ch=[[0,spec['hook']['label']]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
d=json.load(open(P)); st=lambda n,a,b,t,x:dict(file=n,lines=[a,b],title=t,text=x)
d.update(title="Python Excel automation: a daily report that sends itself",h1="Nobody touches the keyboard, and the Excel report arrives",
dek="Type 15 lines of Python. They read your list of sales, make an Excel report with a chart and send it. Then Windows starts them every morning.",
description="Python Excel automation for beginners: 15 lines with pandas make a daily Excel report and send it, and the Windows Task Scheduler starts them every morning.",
card="15 lines of Python make the report. Windows starts them every morning.",
tech="Python and Excel",stack=["Python","pandas","openpyxl","Windows Task Scheduler"],level="For beginners. You type every line, the steps are explained. No account and no key.",project="projects/morning-excel-report/build_it",
files=[f"steps/step{n}.py" for n in("1_all_sales","2_last_day","3_repaired","4_report","5_send")]+["send.py","every_morning.py","look.py","prompts.txt"],
steps=[st("step1_all_sales.py","sales = pd","total =","1. Read the whole list","pandas reads a table in one line. Units times price gives the money of every row."),
st("step2_last_day.py",'sales["Date"]',"total =","2. Only the newest day","It says 2 November, and the list ends in February. For us 11/02 is 11 February. pandas guessed month first. There is no error, until the 13th: then the program stops, because there is no month 13."),
st("step3_repaired.py",'sales["Date"]','sales["Date"]',"3. Never let it guess","Write the format: day, month, year. Now every date is right."),
st("step4_report.py","products =","days =","4. The money of each product and each day","<code>groupby</code> makes one sum for each name. <code>tail(7)</code> keeps the last seven days. <code>make_excel</code> is a ready file, written by Claude."),
st("step5_send.py","make_excel(","send(","5. Make the file, and send it","Without a bot it arrives on a practice phone, a window on your computer. With your own bot it arrives in Telegram."),
st("every_morning.py","return (f","Register-ScheduledTask","6. What Windows is asked to do","You only type <code>python every_morning.py 07:13</code>. This part plans the task: every day at this time, on battery too, and later if the computer was off.")],
chapters=ch,run_lead="The mistake that waits until the 13th, in plain Python: one date, read in two ways. Nothing to install.",thumb_alt="Auto Excel thumbnail: a sales report with seven bars, and a message at 7:13 that says Report is here",
setup='''<li><b>Get the kit</b><a href="files/morning-excel-report.zip">Download the ZIP</a> (small, only this project) and extract it. You need VS Code, Python 3.9 or newer, and Excel or the free LibreOffice.</li>
<li><b>Install the packages</b>Double-click <code>start_here.bat</code>. On Mac and Linux: <code>sh start_here.sh</code>. It tells you whether all is ready.</li>
<li><b>Type a step</b>In VS Code: File, Open Folder, <code>build_it</code>. Make a new file <code>my_report.py</code>, type the step and run it.<div class="cmd"><span>python my_report.py</span><button>Copy</button></div></li>
<li><b>Every morning</b>Write your own time. <code>off</code> in the place of the time stops it.<div class="cmd"><span>python every_morning.py 07:13</span><button>Copy</button></div></li>
<li><b>Check it</b>It tries your program with a list that it has never seen. 6 of 7 means right, 7 of 7 means that you solved the challenge too.<div class="cmd"><span>python check_me.py</span><button>Copy</button></div></li>''',
know="<div><h3>The computer must be on</h3><p>And you must be signed in. If it was off at that time, the report comes some time after you switch it on.</p></div><div><h3>The laptop should stay off?</h3><p>The same project has a second version: GitHub makes the report and sends it to your Telegram. You need a free GitHub account for it.</p></div><div><h3>Keep private things private</h3><p>Everybody with the link of a published Google Sheet can read it. Keep names and phone numbers of customers out, and never show your bot’s token.</p></div>",
github="The kit, the file of every step, the sample list, the checker and its tests. The version with GitHub Actions is there, too.",
turn="Put your own list into sales.csv and choose your time. Then share at what time your report comes.",share="My Excel report now makes itself every morning, with 15 lines of Python: ",
needs="VS Code, Python 3.9+, and Excel or LibreOffice",seconds=round(tl['scenes'][-1]['end']))
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
