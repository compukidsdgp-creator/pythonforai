import json,random,time,urllib.request,cv2,numpy as np
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from ultralytics import YOLO
d=json.load(open('annotations/instances_val2017.json'))
im={i['id']:i for i in d['images']}; A=defaultdict(list)
for a in d['annotations']:
    if not a['iscrowd']: A[a['image_id']].append(a)
def area(i,c): return max([a['bbox'][2]*a['bbox'][3]/(im[i]['width']*im[i]['height']) for a in A[i] if a['category_id']==c] or [0])
big=[i for i in im if area(i,1)>.25]                       # one large person, like a webcam view
pos=[i for i in big if area(i,77)>.004]; none=[i for i in big if not area(i,77)]
random.seed(1); neg=random.sample(none,300)
def get(i):
    for _ in range(3):
        try: return i,cv2.imdecode(np.frombuffer(urllib.request.urlopen(im[i]['coco_url'].replace('https','http'),timeout=30).read(),'uint8'),1)
        except Exception: time.sleep(1)
    return i,None
P={i:x for i,x in ThreadPoolExecutor(16).map(get,pos+neg) if x is not None}
pos=[i for i in pos if i in P]; neg=[i for i in neg if i in P]
print('RESULT photos with phone',len(pos),'without',len(neg))
for m in ('yolo26n','yolo26s','yolo26m'):
    M=YOLO(m+'.pt'); t=time.time(); c={}
    for i in pos+neg: c[i]=max(M(P[i],classes=[67],conf=.1,verbose=False)[0].boxes.conf.tolist() or [0])
    ms=(time.time()-t)/len(c)*1000
    for k in (.25,.35,.4,.5): print('RESULT',m,'conf',k,'found %.0f%%'%(100*np.mean([c[i]>=k for i in pos])),'false alarms %.1f%%'%(100*np.mean([c[i]>=k for i in neg])),'ms %.0f'%ms)
