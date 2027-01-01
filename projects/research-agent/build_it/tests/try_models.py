"""Every step with the real models and the real Wikipedia (project-research-build.yml)."""
import os, subprocess, sys, tempfile, shutil, time
from pathlib import Path
K = Path(__file__).resolve().parents[1]
Q2 = [q for q in os.environ.get("QUESTIONS", "").split("|") if q]
for m in os.environ["MODELS"].split():
    d = Path(tempfile.mkdtemp()) / "k"; shutil.copytree(K, d)
    b = d / "brain.py"; b.write_text(b.read_text(encoding="utf-8").replace('MODEL = "gemma4:e2b"', f'MODEL = "{m}"'), encoding="utf-8")
    h = d / "hands.py"; h.write_text(h.read_text(encoding="utf-8").replace("webbrowser.open(link(note))", "print(link(note))"), encoding="utf-8")
    jobs = [(s.stem, s.read_text(encoding="utf-8")) for s in sorted((K / "steps").glob("*.py")) if s.stem[4] in os.environ.get("STEPS", "1234567")]
    six = (K / "steps/step6_proof.py").read_text(encoding="utf-8"); old = six.split('question = "')[1].split('"\n')[0]
    jobs += [(q, six.replace(old, q)) for q in Q2]
    for name, code in jobs:
        (d / "my_agent.py").write_text(code, encoding="utf-8"); t = time.time()
        r = subprocess.run([sys.executable, "my_agent.py"], cwd=d, input=os.environ.get("PROOF", "1") + "\n", capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"})
        print(f"\n##### {m} | {name} | {time.time() - t:.0f} s\n{r.stdout[-5000:]}{r.stderr[-800:]}", flush=True)
