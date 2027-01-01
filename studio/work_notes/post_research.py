import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/"blog/posts/ai-research-agent-python/post.json"
tl=json.load(open(R/'studio/build/pfa_research_agent/timeline.json'))
spec={s['id']:s for s in json.load(open(R/'studio/specs/pfa_research_agent.json'))['scenes']}
ch=[[0,spec['hook']['label']]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
d=dict(video="pfa_research_agent",name="AI research agent",title="Build your first AI agent in Python, free",h1="An AI agent that shows its proof",
dek="Type 16 lines of Python. Your agent searches Wikipedia, reads, keeps notes and writes a report, and every sentence names its proof. It runs on your own computer.",
description="AI agent kaise banaye: build a free research agent in Python with Ollama and Gemma 4. Six steps, 16 lines, a memory, and a check for every sentence.",
card="Type 16 lines and get an agent that proves every sentence.",
thumb_alt="AI agent thumbnail: a yawning emoji, the words build your first AI agent, and a marked sentence with the word proof",
category="Projects",tech="AI agents",stack=["Python","Ollama","Gemma 4","Wikipedia API"],level="For beginners. You type every line yourself.",
project="projects/research-agent/build_it",files=["steps/step1_ask.py","steps/step2_choose.py","steps/step3_do.py","steps/step4_loop.py","steps/step5_memory.py","steps/step6_proof.py","brain.py","hands.py","proof.py"],
steps=[
dict(file="step1_ask.py",lines=["question = ","print(think"],title="1. Only the brain",text="The AI model answers, and it sounds right. But it names no source."),
dict(file="step2_choose.py",lines=["talk = ","print(step)"],title="2. Show it the tools",text="Now the model does not answer. It asks for a step, for example a search. talk is the diary of the agent."),
dict(file="step3_do.py",lines=["result = ","print(result)"],title="3. Python does it",text="The AI decides, Python works. That is the whole secret of an agent."),
dict(file="step4_loop.py",lines=["for turn in","print(result)"],title="4. A loop that gets stuck",text="Four rounds, and four times the same search. The result stands on your screen, but not in the diary."),
dict(file="step5_memory.py",lines=["talk += ","break"],title="5. The memory",text="Write the step and its result into the diary. Now the agent goes on by itself and stops when it has enough notes."),
dict(file="step6_proof.py",lines=["text = report","hands.show"],title="6. The report and the red pen",text="A fresh request sees only the question and the notes. Then plain Python compares every sentence with its note, and you open the proof in the browser."),
dict(file="proof.py",lines=["def fits","return bool"],title="What OK really means",text="Half of the important words, every number and every “not” stand in the note. It compares words. It does not understand them.")],
chapters=ch,run_lead="The red pen without the AI: two notes and three sentences. Run it, then look at the first OK again.",
setup='''<li><b>Get the code</b><a href="files/ai-research-agent-python.zip">Download the ZIP</a> (small, only this project) and extract it. You need Python 3.12 from python.org, with “Add python.exe to PATH” ticked, VS Code, and Ollama from ollama.com. 16 GB RAM is best, with 8 GB close all other programs.</li>
<li><b>Open the folder</b>In VS Code: File, Open Folder, <code>build_it</code>. Then Terminal, New Terminal. This also brings the AI model, about 7 GB, one time. On a Mac or Linux type <code>sh start_here.sh</code>.<div class="cmd"><span>.\\start_here.bat</span><button>Copy</button></div></li>
<li><b>Make an empty file</b>Call it <code>my_agent.py</code>. Type a step, save it with Ctrl+S and run it. Mac and Linux: <code>python3</code>.<div class="cmd"><span>python my_agent.py</span><button>Copy</button></div></li>
<li><b>Prove it</b>This runs your own file with a pretend brain. 7 of 7 means that you solved the challenge too.<div class="cmd"><span>python check_me.py</span><button>Copy</button></div></li>''',
know='''<div><h3>What is the difference to a chatbot?</h3><p>A chatbot answers. An agent works in a loop: it chooses a step, looks at the result and chooses again, until it knows enough.</p></div><div><h3>Can I trust an OK?</h3><p>Not blindly. Our agent wrote that yawning occurs when the blood contains more carbon dioxide. The real sentence on <a href="https://en.wikipedia.org/wiki/Yawn">Wikipedia</a> begins with “One study states that”, and the same paragraph adds that more oxygen does not make people yawn less. Open the proof and read around it.</p></div><div><h3>How fast is it?</h3><p>On 1 January 2027 a whole report took about 50 seconds on a rented Windows computer without a graphics card.</p></div><div><h3>What leaves my computer?</h3><p>The search words and the page names go to Wikipedia, and the search words can repeat your question. So ask nothing private. The notes and the report stay with you. When you copy a sentence, name the page: the texts are under CC BY-SA 4.0.</p></div><div><h3>What is it not for?</h3><p>News, health and money. Pages can be old or wrong, and a small model sometimes picks a page that does not fit.</p></div>''',
github="The kit, the file of every step, the checker and its tests, under the MIT licence. A longer version with an automatic repair of the report is there too.",turn="Ask your agent something strange. Then open one proof yourself and tell us: did it pass or fail?",
share="I built my first AI agent in Python, and it shows its proof: ",needs="Python 3.12, VS Code, Ollama, 16 GB RAM (8 GB is tight), about 8 GB of free space",seconds=round(tl['scenes'][-1]['end']))
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
