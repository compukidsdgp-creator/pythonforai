import json,subprocess; from pathlib import Path; from faster_whisper import WhisperModel
import numpy as np
m=WhisperModel("large-v3",device="cpu",compute_type="int8"); D=json.load(open("studio/bengali/pfa_phone_distraction.json"))
for f in sorted(Path("studio/bengali").glob("*/*.flac")):
    sc,i=f.stem.split("_")[:2]; a=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",str(f),"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True,check=True).stdout,np.float32)
    print("BN",f.parent.name,f.stem,round(len(a)/16000,1),"s |",D[sc][int(i)-1],"|"," ".join(s.text.strip() for s in m.transcribe(a,language="bn",beam_size=5)[0]),flush=True)
