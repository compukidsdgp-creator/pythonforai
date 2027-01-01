import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/"blog/posts/xlookup-vs-vlookup-index-match/post.json"
tl=json.load(open(R/'studio/build/pfa_xlookup/timeline.json')); spec={s['id']:s for s in json.load(open(R/'studio/specs/pfa_xlookup.json'))['scenes']}
ch=[[0,spec['hook']['label']]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
d=json.load(open(P)); st=lambda n,a,b,t,x:dict(file=n,lines=[a,b],title=t,text=x)
F="steps/formulas.txt".split("/")[1]
d.update(title="XLOOKUP vs VLOOKUP vs INDEX-MATCH, and a Python check",h1="One new column, and VLOOKUP loses ₹242 without an error",
dek="Type the same lookup in three ways. Add one column, and one bill is wrong. Then write 13 lines of Python that look for risky VLOOKUPs in a whole folder of Excel files.",
description="XLOOKUP vs VLOOKUP vs INDEX-MATCH on one bill: type all three, see which one breaks, and find risky VLOOKUPs in every Excel file with 13 lines of Python.",
card="Three formulas, one new column, one wrong bill. And 13 lines of Python that warn you.",
tech="Excel and Python",stack=["Excel","LibreOffice","Python","openpyxl"],level="For beginners. You can write =SUM(A1:A5). Every formula and every line is explained.",project="projects/lookup-doctor/build_it",
files=["steps/formulas.txt","steps/step6a_find.py","steps/step6b_warn.py","prompts.txt"] if (R/"projects/lookup-doctor/build_it/prompts.txt").exists() else ["steps/formulas.txt","steps/step6a_find.py","steps/step6b_warn.py"],
steps=[st(F,"1  C2","1  C2","1. VLOOKUP, and tea costs 480","Find the code of A2 in column A of the sheet Prices, and give back the fifth column. The price is wrong: without the fourth part the list must be in order, and ours is not. Without FALSE, Excel may give another wrong price than LibreOffice in the film."),
st(F,"2  C2","2  C2","2. FALSE means exactly this code","Now it is 260. Mark C2 to C6 and press Ctrl + D to fill the formula down. The bill is 1,567."),
st(F,"3  D2","3  D2","3. INDEX-MATCH, a team of two","MATCH says in which row the code is. INDEX takes the price from that row. No column is counted."),
st(F,"4  E2","4  E2","4. XLOOKUP","What to find, where to find it, which column to give back, and your own words if it is not there. Be careful: a total simply leaves the words out."),
st(F,"5  Sheet","5  Sheet","5. The new column","VLOOKUP still counts to five, and the fifth column is now the buying price: 1,325. The other two hold their column and stay at 1,567."),
st("step6a_find.py","for file in","print(","6. Python looks through a folder","Every file, every sheet, every row, every cell. If VLOOKUP is in the formula, print the name of the file and the cell."),
st("step6b_warn.py","note =","print(","7. Warn where FALSE is missing","Three new lines. In the four sample files 3 of 23 formulas have no FALSE.")],
chapters=ch,run_lead="The same three ways in plain Python: run it, and watch what one new column does. Nothing to install.",
setup='''<li><b>Get the kit</b><a href="files/lookup-doctor.zip">Download the ZIP</a> (small, only this project) and extract it. For XLOOKUP you need Excel 2021 or newer, Microsoft 365, Excel for the web, or the free LibreOffice 24.8 or newer.</li>
<li><b>Install one package</b>Double-click <code>start_here.bat</code>. On Mac and Linux: <code>sh start_here.sh</code>. It installs openpyxl, which reads Excel files.</li>
<li><b>Type the formulas</b>Open <code>shop.xlsx</code>, press Enable Editing if Excel shows a yellow bar, and fill the three columns. Save and close the file.</li>
<li><b>Write your doctor</b>In VS Code: File, Open Folder, <code>build_it</code>. New file <code>my_doctor.py</code>.<div class="cmd"><span>python my_doctor.py</span><button>Copy</button></div></li>
<li><b>Check it</b>It calculates your formulas itself and gives your doctor a file that it has never seen. 6 of 7 means right, 7 of 7 means that you solved the challenge too.<div class="cmd"><span>python check_me.py</span><button>Copy</button></div></li>''',
know="<div><h3>Which one should you use?</h3><p>XLOOKUP in Excel 2021 or newer, Microsoft 365 and Google Sheets. INDEX-MATCH if the file must open in Excel 2016 or 2019, too. In an old VLOOKUP, look for FALSE, and check the column number after every new column.</p></div><div><h3>The film shows LibreOffice</h3><p>We filmed on a Windows computer without Microsoft Excel, on 2 January 2027. The formulas are written in the same way in Excel. If your program does not take a comma, write a semicolon.</p></div><div><h3>Your own files</h3><p>Put copies into the folder <code>office</code>. The doctor only reads. Don’t put your customers’ data in a public GitHub repo or in an AI chat.</p></div>",
github="The kit, all formulas, both Python files, the checker and its tests. The larger doctor.py is there, too: it also writes the safe formulas for you.",
turn="Let your doctor look at copies of your own files. Then share how many dangers it found.",share="13 lines of Python checked my Excel files for risky VLOOKUPs: ",
needs="Excel 2021+, Microsoft 365 or LibreOffice 24.8+, and Python 3.9+ for the last part",seconds=round(tl['scenes'][-1]['end']))
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
