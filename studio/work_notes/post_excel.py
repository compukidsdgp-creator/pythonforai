import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/"blog/posts/excel-sales-dashboard/post.json"
tl=json.load(open(R/'studio/build/pfa_excel_dash/timeline.json')); spec={s['id']:s for s in json.load(open(R/'studio/specs/pfa_excel_dash.json'))['scenes']}
ch=[[0,spec['hook']['label']]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
d=json.load(open(P)); st=lambda n,a,b,t,x:dict(file=n,lines=[a,b],title=t,text=x)
d.update(title="Build an Excel sales dashboard with Python",h1="Change one sale, and the whole Excel dashboard moves",
dek="Type 30 lines of Python. They turn 144 raw sales into an Excel dashboard with living formulas, totals and a chart. On the way, one total says zero, and you find out why.",
description="Build an Excel sales dashboard with Python and openpyxl: 30 lines, SUMIFS, totals, a chart, and the repair for numbers that arrive in Excel as text.",
card="30 lines of Python, 144 raw sales, one living Excel dashboard.",thumb_alt="Excel dashboard thumbnail: a green dashboard with a chart, and a total that says zero",
tech="Excel and Python",stack=["Python","openpyxl","Excel"],level="For beginners. You type every line, the seven steps are explained.",project="projects/excel-sales-dashboard/build_it",
files=[f"steps/step{n}.py" for n in("1_raw_rows","2_revenue","3_regions","4_totals","5_repaired","6_chart","7_look")]+["look.py","prompts.txt"],
steps=[st("step1_raw_rows.py","rows = csv","ws.append","1. The raw rows","Every line of the CSV file goes into the sheet Sales, one below the other."),
st("step2_revenue.py","ws.append",'ws["F1"]',"2. Write formulas, not answers","<code>n</code> is the number of the row. So one line writes 144 formulas, from <code>=D2*E2</code> to <code>=D145*E145</code>."),
st("step3_regions.py","board = wb",'board[f"B{n}"]',"3. One total for each region","Add column F, but only the rows in which column B has the name that stands beside the formula."),
st("step4_totals.py",'board["A1"]','board["B2"]',"4. Two totals, and one is zero","The money is right, the units are 0. A CSV file holds only text. Excel multiplies text that looks like a number, but SUM leaves it out."),
st("step5_repaired.py","if n > 1","row[3:]","5. One line repairs it","<code>int</code> turns units and price into numbers, in every row below the headings. Now they stand on the right side of the cell."),
st("step6_chart.py","names =","board.add_chart","6. The chart looks at the cells","It gets the places of the names and the numbers, not the numbers themselves. So it follows every change."),
st("step7_look.py","dress(wb)","dress(wb)","7. The look, in one line","<code>look.py</code> was written by Claude. It changes colours, sizes and the ₹ sign, and no formula.")],
chapters=ch,run_lead="The mistake from the video, in plain Python: the same column as text and as numbers. Run it, then change a sale. Nothing to install.",
setup='''<li><b>Get the kit</b><a href="files/excel-sales-dashboard.zip">Download the ZIP</a> (small, only this project) and extract it. You need VS Code, Python 3.9 or newer, and a program that opens Excel files: Microsoft Excel, Excel for the web, or the free LibreOffice.</li>
<li><b>Install one package</b>Double-click <code>start_here.bat</code>. On Mac and Linux: <code>sh start_here.sh</code>. It installs openpyxl and tells you whether all is ready.</li>
<li><b>Type a step</b>In VS Code: File, Open Folder, <code>build_it</code>. Make a new file <code>my_dashboard.py</code>, type the step and run it.<div class="cmd"><span>python my_dashboard.py</span><button>Copy</button></div></li>
<li><b>Open dashboard.xlsx</b>Double-click it in the folder. Close it before you run the program again, or you get a PermissionError.</li>
<li><b>Check it</b>It adds two sales to a copy of the data, runs your program and counts every formula again. 6 of 7 means right, 7 of 7 means that you solved the challenge too.<div class="cmd"><span>python check_me.py</span><button>Copy</button></div></li>''',
know="<div><h3>Every run makes a new file</h3><p>The old dashboard.xlsx is replaced. New sales belong in <code>data/sales.csv</code>. Changed something by hand? Save it under another name first.</p></div><div><h3>The film shows LibreOffice</h3><p>We filmed on a Windows computer without Microsoft Excel, on 1 January 2027. The file is a normal .xlsx with formulas that Excel has, too.</p></div><div><h3>Keep real sales private</h3><p>This data is made up for teaching. Don’t put your customers’ data in a public GitHub repo or in an AI chat.</p></div>",
github="The kit, the file of every step, the sample data, the checker and its tests. The older workbook with months and cards is there, too.",
turn="Put your own list into sales.csv: a shop, a club, your expenses. Then share what your dashboard shows.",share="I made an Excel dashboard with 30 lines of Python: ",
needs="VS Code, Python 3.9+, and Excel, Excel for the web or LibreOffice",seconds=round(tl['scenes'][-1]['end']))
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
