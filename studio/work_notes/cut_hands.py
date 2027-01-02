"""Cuts Jarvis's own answers out of the film: one clip for each spoken answer of the script."""
import json, subprocess, sys
from pathlib import Path
S=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(S))
import clips, film
V="pfa_jarvis_control"; LEAD=1.2
T={"नोटपैड खोल रहा हूँ।":("3b",0),"मिल गया, खोल रहा हूँ।":("6a",0),"मिल गया, खोल रहा हूँ। ♪":("6b",3.5),"ठीक है, नहीं खोलता।":("4a",0),"यह मुझे अभी नहीं आता।":("5a",0)}
F=film.Film(V,{})
ans={}
for text,(k,more) in T.items():
    a,b=F.at(f"{k}: answers")-.1,F.at(f"{k}: answered")+.1+more
    out=S/f"voice/{V}/{clips.key('film',text)}.opus"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",str(a),"-t",str(b-a),"-i",str(S/f"film/{V}/film.mp4"),"-vn","-af",f"adelay={int(LEAD*1000)}:all=1,loudnorm=I=-17:TP=-2","-ac","1","-ar","48000","-c:a","libopus","-b:a","64k",str(out)],check=True)
    print(k,text,round(b-a+LEAD,2))
