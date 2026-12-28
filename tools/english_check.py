"""Listens to the English lines with Whisper and prints those that differ from the script.  python3 tools/english_check.py <id> ...  (english-check.yml)"""
import difflib,json,re,subprocess,sys; import numpy as np; from pathlib import Path; from faster_whisper import WhisperModel
sys.path.insert(0,"tools"); from english_voice import key
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8"); P=lambda s:re.sub(r"[^a-z0-9 ]","",s.lower().replace("-"," "))
for v in sys.argv[1:]:
    D=json.load(open(f"studio/english/{v}.json"))
    for sc in D:
        for i,t in enumerate(D[sc],1):
            a=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f"studio/english/{v}/{key(t)}.opus","-f","f32le","-ac","1","-ar","16000","-"],capture_output=True,check=True).stdout,np.float32)
            g=" ".join(s.text.strip() for s in m.transcribe(a,language="en",beam_size=5)[0]); r=difflib.SequenceMatcher(None,P(t).split(),P(g).split()).ratio()
            print(f"EN {r:.2f} {sc} {i} | {t} | {g}" if r<.97 else f"EN ok {sc} {i}",flush=True)
