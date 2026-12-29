"""Listens to the English or Bengali lines with Whisper and prints those that differ from the script.  python3 tools/language_check.py en|bn <id> ...  (language-check.yml)"""
import difflib,json,re,subprocess,sys; import numpy as np; from pathlib import Path
sys.path.insert(0,"tools"); from language_voice import key, FOLDER
L=sys.argv[1]
from faster_whisper import WhisperModel      # Whisper alone spells Bengali badly: this one won the Bengali.AI competition (speech from Bangladesh)
m=WhisperModel("large-v3-turbo" if L=="en" else "SayedShaun/bengali-whisper-medium-ct2",device="cpu",compute_type="int8"); hear=lambda a:" ".join(s.text.strip() for s in m.transcribe(a,language=L,beam_size=5)[0])
P=lambda s:re.sub(r"[^a-z0-9\u0980-\u09ff ]","",s.lower().replace("-"," "))
for v in sys.argv[2:]:
    D=json.load(open(f"studio/{FOLDER[L]}/{v}.json"))
    for sc in D:
        for i,t in enumerate(D[sc],1):
            a=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f"studio/{FOLDER[L]}/{v}/{key(L,t)}.opus","-f","f32le","-ac","1","-ar","16000","-"],capture_output=True,check=True).stdout,np.float32)
            g=hear(a); r=difflib.SequenceMatcher(None,P(t).split(),P(g).split()).ratio() if L=="en" else difflib.SequenceMatcher(None,P(t).replace(" ",""),P(g).replace(" ",""),autojunk=False).ratio()      # Bengali: letters, because words are joined differently
            print(f"{L.upper()} {r:.2f} {sc} {i} | {t} | {g}" if r<.97 else f"{L.upper()} ok {sc} {i}",flush=True)
