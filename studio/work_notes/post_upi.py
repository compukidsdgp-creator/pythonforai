import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/"blog/posts/upi-scams/post.json"
tl=json.load(open(R/'studio/build/pfa_upi_scams/timeline.json'))
spec={s['id']:s for s in json.load(open(R/'studio/specs/pfa_upi_scams.json'))['scenes']}
ch=[[0,spec['hook']['label']]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
d=dict(video="pfa_upi_scams",name="UPI scam detector",title="UPI scam se kaise bache: build a scam detector",h1="Build your own UPI scam detector",
dek="Type 17 lines of Python, and a big red, yellow or green light tells you what a QR code will really do, before you pay.",
description="UPI scam se kaise bache: write 17 lines of Python that read a QR code and warn you in big letters. With five tricks that need no code, and what to do if money is gone.",
card="Type 17 lines of Python and see what a QR code will really do.",
thumb_alt="UPI Scam Detector thumbnail: a false refund message with a QR code next to a red traffic light that says you pay 4,999 rupees",
category="Projects",tech="Online safety",stack=["Python","OpenCV"],level="For beginners. You type every line yourself.",
project="projects/upi-shield/build_it",files=["steps/step1_read.py","steps/step2_take_apart.py","steps/step3_warn.py","steps/step4_my_shop.py","steps/step5_repair.py","steps/step6_any_photo.py","photo.py","sign.py"],
steps=[
dict(file="step1_read.py",lines=["text = photo.read","print(text)"],title="1. Read the code",text="A QR code is only a line of text. The ready file photo.py finds the code in the picture and gives you that text."),
dict(file="step2_take_apart.py",lines=["link = urlsplit","cost = parts"],title="2. Take the line apart",text="pa is the UPI ID that gets the money, am is the amount. Every name comes with a list, so [0] takes the first item."),
dict(file="step3_warn.py",lines=["cost = ","sign.show"],title="3. Show the red light",text="Many shop codes carry no amount. Then the sign says money, and the program does not stop with an error."),
dict(file="step4_my_shop.py",lines=["if parts[","else:"],title="4. Guard a shop, the wrong way",text="This compares the name in the code. A stranger pastes his own sticker with the same name, and the light is green for him too."),
dict(file="step5_repair.py",lines=["MY_ID = ","MY_ID = "],title="5. Repair it",text="Anybody can write any name into a code. The money follows the UPI ID, so write down your real one."),
dict(file="step5_repair.py",lines=["if to == MY_ID","sign.show(\"green\""],title="Compare the ID, not the name",text="Now the sticker is red and the real code is green. Test both, every time you change the rule."),
dict(file="step6_any_photo.py",lines=["while True:","continue"],title="6. Any photo, one after the other",text="A window lets you choose a photo. A code that is no payment gets a yellow light, and the loop goes on with the next one.")],
chapters=ch,run_lead="This is the heart of the program. Change the amount or the message and run it here, nothing to install.",
setup='''<li><b>Get the code</b><a href="files/upi-scams.zip">Download the ZIP</a> (small, only this project) and extract it. You need Python 3.12 from python.org, with “Add python.exe to PATH” ticked, and VS Code.</li>
<li><b>Open the folder</b>In VS Code: File, Open Folder, <code>build_it</code>. Then Terminal, New Terminal. On a Mac or Linux type <code>sh start_here.sh</code>.<div class="cmd"><span>.\\start_here.bat</span><button>Copy</button></div></li>
<li><b>Make an empty file</b>Call it <code>my_shield.py</code>. Type a step, save it with Ctrl+S and run it. Mac and Linux: <code>python3</code>.<div class="cmd"><span>python my_shield.py</span><button>Copy</button></div></li>
<li><b>Prove it</b>This tests your own file with five codes. 7 of 7 means that you solved the challenge too.<div class="cmd"><span>python check_me.py</span><button>Copy</button></div></li>''',
know='''<div><h3>The one rule</h3><p>To receive money from somebody, you never scan a code and never type a UPI PIN. <a href="https://npci.org.in/what-we-do/upi/upi-safety-shield">NPCI</a>, which runs UPI, says the same.</p></div><div><h3>Money already gone?</h3><p>Call <b>1930</b> at once, then tell your bank and report on <a href="https://cybercrime.gov.in">cybercrime.gov.in</a>. Keep the reference number, the time and the screenshots.</p></div><div><h3>What do the lights mean?</h3><p>Green: the money goes to the UPI ID in your <code>MY_ID</code>. Red: money will go out, which is normal in an honest shop, so read the name and the amount before you pay. Yellow: no UPI link was found. The program cannot tell you if a person is honest, and it does not read Bharat QR, another kind of payment code that begins with 000201.</p></div><div><h3>Five tricks without a QR code</h3><p>A payment request you do not expect: cancel it. A screenshot of a payment: look into your own bank app. “I sent you money by mistake”: talk to your bank. A helpline number from the internet: take it from your bank's app. An app file in a chat: never open it.</p></div><div><h3>Can I check my own photos?</h3><p>Yes. Take a straight, sharp photo or a screenshot and choose it in the window. The picture stays on your computer.</p></div><div><h3>Does it work on a phone?</h3><p>This program needs a computer. On the phone, read the name that your UPI app shows before you type the PIN.</p></div>''',
github="The kit, the file of every step, the practice photos, the checker and its tests, under the MIT licence. The full version with a web page is there too.",turn="Write the words on the light in Hindi, or put your own UPI ID into MY_ID and check the code on your counter every morning.",
share="I built my own UPI scam detector in Python: ",needs="A computer with Python 3.12 and VS Code",seconds=round(tl['scenes'][-1]['end']))
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
