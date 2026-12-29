"""The door for Meta:  uvicorn server:app --port 8000
Meta gets its 200 at once. The thinking happens afterwards, one message at a time."""
import json
import os
import queue
import sys
import threading
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Response

import bot
import meta

if meta.missing():
    sys.exit("Please set first: " + ", ".join(meta.missing()) + ". No Meta account yet? Try: python practice.py")
jobs = queue.Queue()


def worker():
    con = bot.connect()
    bot.catch_up(con, meta.send)
    while (line := jobs.get()) is not None:
        try:
            bot.work(con, line, meta.send)
        except Exception as x:                                 # one bad message must not stop the desk
            print("message", line, "failed:", type(x).__name__)
    con.close()


@asynccontextmanager
async def life(app):
    t = threading.Thread(target=worker)
    t.start()
    yield
    jobs.put(None)
    t.join()


app = FastAPI(lifespan=life, docs_url=None, redoc_url=None, openapi_url=None)


@app.get("/webhook")
def hello(request: Request):
    """Meta asks once: do you know our secret word?"""
    q = request.query_params
    if q.get("hub.mode") == "subscribe" and q.get("hub.verify_token") == os.environ["WA_VERIFY"]:
        return Response(q.get("hub.challenge", ""), media_type="text/plain")
    return Response(status_code=403)


@app.post("/webhook")
async def message(request: Request):
    body = await request.body()
    if len(body) > 1_000_000 or not bot.genuine(body, request.headers.get("X-Hub-Signature-256"), os.environ["WA_APP_SECRET"]):
        return Response(status_code=403)
    data, con = json.loads(body), bot.connect()
    try:
        for m in bot.read(data):
            line = bot.save(con, *m)
            if line:
                jobs.put(line)
        for meta_id, status in bot.reports(data):
            bot.report(con, meta_id, status)
    finally:
        con.close()
    return Response(status_code=200)
