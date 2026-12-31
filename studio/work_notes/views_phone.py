import json
t={s['id']:s for s in json.load(open('/home/claude/pythonforai/studio/build/pfa_phone_app/timeline.json'))['scenes']}
def at(s,i,f): return round(t[s]['steps'][i]+t[s]['lens'][i]*f-t[s]['start'],1)
P=[150,0,780,1000]
V={"app":["hook",1,.8,P],"icon":["six",3,.75,[150,0,780,700]],"air":["offline",0,.93,P],"code":["five",5,.6,[0,10,1080,960]],"orange":["yours",2,.4,[150,0,780,1000]],
"gone":["stuck",1,.4,[0,0,1080,460]],"three":["stuck",0,.15,[0,0,1080,620]],"empty":["why",0,.6,[0,120,1080,420]],"store":["four",1,.97,[1110,40,760,760]],"still":["four",3,.8,[0,0,1080,620]],
"chrome":["six",0,.95,[150,0,780,700]],"menu":["six",2,.2,P,.1],"add":["six",2,.95,P,.1]}
json.dump({k:[f"{v[0]}+{at(*v[:3])}",v[3],v[4] if len(v)>4 else 1.8] for k,v in V.items()},open('/home/claude/work/views_phone.json','w'))
