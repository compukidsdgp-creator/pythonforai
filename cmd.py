def t(x,y,w=1.5):
    tap((x%342-6)*3.273,(y-6)*3.273); time.sleep(w)
NS["t"]=t if False else t
