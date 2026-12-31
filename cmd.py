import threading
def watch(fn, every=20):
    stop=[0]
    def w():
        while not stop[0]:
            time.sleep(every)
            try: pic("w")
            except Exception: pass
    th=threading.Thread(target=w); th.start()
    try: fn()
    finally: stop[0]=1; th.join()
F.LOG["events"].clear(); F.T0[0]=time.time()
F.ready(); pic("ready")
watch(F.steps)
