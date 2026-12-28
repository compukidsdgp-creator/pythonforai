"""The recorded talk of the video: our narrator's recordings go into the real Jarvis, and Jarvis answers in his own voice."""
import json, os, resource, subprocess, sys, time
from pathlib import Path
import numpy as np, soundfile as sf
R = Path("../../studio"); sys.path.insert(0, str(R)); import clips as C
import brain, ears, jarvis, mouth, skills
wav = lambda f: np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',str(f),'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,np.float32)
Q = ["जार्विस, अभी समय क्या हुआ है?","जार्विस, नोट करो कि कल फ़ीस जमा करनी है।","जार्विस, आसमान नीला क्यों दिखता है?","जार्विस, बारिश कैसे होती है?","जार्विस, इसे और आसान करके बताओ।","जार्विस, पाइथन क्या है?","जार्विस, चाँद क्यों चमकता है?","जार्विस, इसे और आसान करके बताओ।","जार्विस, परीक्षा से पहले घबराहट हो तो क्या करूँ?","जार्विस, आज मौसम कैसा है?"]
subprocess.run(["ollama", "pull", brain.MODEL], check=True, capture_output=True); ears.to_text(np.zeros(16000, np.float32)); mouth.make("तैयार"); brain.think("नमस्ते"); brain.memory.clear()
out = R / "voice/pfa_jarvis"; log = []; os.environ["TZ"] = "Asia/Kolkata"; time.tzset()
def speak(text):
    a, sr = mouth.make(text); sf.write("a.wav", a, sr); subprocess.run(["ffmpeg","-loglevel","error","-y","-i","a.wav","-c:a","libopus","-b:a","64k",str(out / (C.key("jarvis", text) + ".opus"))], check=True); return len(a) / sr
for q in Q:
    t0 = time.time(); heard = ears.to_text(wav(out / (C.key("rohit", q) + ".opus"))); t1 = time.time(); question = jarvis.called(heard); a = jarvis.answer(question) if question else None; t2 = time.time(); s = speak(a) if a else 0; t3 = time.time()
    job = skills.find(question) if question else None
    log.append(dict(said=q, heard=heard, by=job.__name__ if job else "brain" if a else None, answer=a, hear=round(t1-t0,1), think=round(t2-t1,1), make=round(t3-t2,1), sound=round(s,1))); print(json.dumps(log[-1], ensure_ascii=False), flush=True)
for t in ("जी, बोलिए।",): speak(t)
print("python memory MB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024); print(subprocess.run(["ollama", "ps"], capture_output=True, text=True).stdout)
Path("tests/real_talk.json").write_text(json.dumps(dict(day=time.strftime("%d %b %Y"), brain=brain.MODEL, ears=ears.MODEL, voice=mouth.VOICE, talk=log), ensure_ascii=False, indent=1), encoding="utf-8")
from face import Face
import threading
f = Face(); f.show("speak", log[0]["answer"])
def snap(): subprocess.run("import -window root tests/face.png", shell=True); f.root.destroy()
f.root.after(2500, snap); f.run()
