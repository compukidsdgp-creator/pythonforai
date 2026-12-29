"""YouTube, Facebook, Instagram and Drive calls used by post.py. Standard library only.
Errors carry a status code and a short reason, never a token, header or address."""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for p in ("tools/yt", "tools/drive"): sys.path.insert(0, str(ROOT / p))
GRAPH, RU = "https://graph.facebook.com/v27.0/", "https://rupload.facebook.com/"
YT, YTU = "https://www.googleapis.com/youtube/v3/", "https://www.googleapis.com/upload/youtube/v3/"


class ApiError(Exception):
    def __init__(self, msg, code=0): super().__init__(msg); self.code = code


def http(method, url, headers=None, data=None, timeout=900, want_headers=False):
    if isinstance(data, dict): data = urllib.parse.urlencode(data).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data, headers or {}, method=method), timeout=timeout) as r:
            b = r.read(); j = json.loads(b) if b.strip()[:1] in (b"{", b"[") else {}
            return (j, r.headers) if want_headers else j
    except urllib.error.HTTPError as e:
        host = urllib.parse.urlsplit(url).netloc.split(".")[-2]
        try:
            err = json.loads(e.read()).get("error", {}); why = (err.get("errors") or [{}])[0].get("reason") or f"code {err.get('code')}, {err.get('error_subcode', '')}"
        except (ValueError, AttributeError): why = ""
        raise ApiError(f"{host} answered {e.code} {why}".strip(), e.code) from None
    except (urllib.error.URLError, TimeoutError): raise ApiError("no answer from " + urllib.parse.urlsplit(url).netloc) from None


class YouTube:
    def __init__(self):
        from yt_token import access_token
        self.h = {"Authorization": "Bearer " + access_token()}
        self.uploads = None

    def get(self, path, **p): return http("GET", YT + path + "?" + urllib.parse.urlencode(p), self.h)

    def send(self, method, path, body, **p): return http(method, YT + path + "?" + urllib.parse.urlencode(p), {**self.h, "Content-Type": "application/json; charset=UTF-8"}, json.dumps(body).encode())

    def upload(self, file, t, publish_at):
        body = {"snippet": {"title": t["title"], "description": t["description"], "tags": t["tags"], "categoryId": "27", "defaultLanguage": "en", "defaultAudioLanguage": "hi"},
                "status": {"privacyStatus": "private", "publishAt": publish_at, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}
        other = {k: t[k] for k in ("hi", "bn") if t.get(k)}
        if other: body["localizations"] = other
        data = Path(file).read_bytes()
        _, h = http("POST", YTU + "videos?uploadType=resumable&part=" + ",".join(body), {**self.h, "Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(len(data))}, json.dumps(body).encode(), want_headers=True)
        return http("PUT", h["Location"], {**self.h, "Content-Type": "video/mp4"}, data)["id"]

    def thumbnail(self, vid, jpg): http("POST", YTU + "thumbnails/set?videoId=" + vid, {**self.h, "Content-Type": "image/jpeg"}, Path(jpg).read_bytes())

    def captions(self, vid, srt, lang="hi"):
        b = "----pfa7d1c"; meta = json.dumps({"snippet": {"videoId": vid, "language": lang, "name": ""}})
        body = f"--{b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n--{b}\r\nContent-Type: application/octet-stream\r\n\r\n{srt}\r\n--{b}--\r\n".encode()
        http("POST", YTU + "captions?uploadType=multipart&part=snippet", {**self.h, "Content-Type": "multipart/related; boundary=" + b}, body)

    def state(self, vid):
        i = self.get("videos", part="status", id=vid).get("items", []); return i[0]["status"] if i else None

    def schedule(self, vid, at):
        """at = time to go public, or None to hold it as a private video."""
        st = {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
        self.send("PUT", "videos", {"id": vid, "status": st | ({"publishAt": at} if at else {})}, part="status")

    def recent(self):
        """The newest 50 uploads: [{id, title, privacy, day}]"""
        if self.uploads is None:
            up = self.get("channels", part="contentDetails", mine="true")["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
            try: ids = [i["contentDetails"]["videoId"] for i in self.get("playlistItems", part="contentDetails", playlistId=up, maxResults=50).get("items", [])]
            except ApiError as e:
                if e.code != 404: raise
                ids = []
            self.uploads = [{"id": v["id"], "title": v["snippet"]["title"], "privacy": v["status"]["privacyStatus"], "day": v["snippet"]["publishedAt"]} for v in (self.get("videos", part="snippet,status", id=",".join(ids))["items"] if ids else [])]
        return self.uploads

    def to_playlist(self, vid, pl, place=None):
        """place = position in a series whose parts are not posted in order; YouTube puts it last without one."""
        have = {p["snippet"]["title"]: p["id"] for p in self.get("playlists", part="snippet", mine="true", maxResults=50).get("items", [])}
        pid = have.get(pl["title"]) or self.send("POST", "playlists", {"snippet": {**pl, "defaultLanguage": "en"}, "status": {"privacyStatus": "public"}}, part="snippet,status")["id"]
        add = lambda more: self.send("POST", "playlistItems", {"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}, **more}}, part="snippet")
        try: add({} if place is None else {"position": place})
        except ApiError:
            if place is None: raise
            add({})          # the owner sorts this playlist by date on YouTube: a position is not allowed there


class Meta:
    def __init__(self):
        tok = os.environ["META_PAGE_TOKEN"].strip(); me = json.loads((ROOT / "posting/meta.json").read_text(encoding="utf-8"))
        q = urllib.parse.urlencode({"fields": "id,access_token,instagram_business_account{id,username}", "limit": 100})
        page = next((p for p in http("GET", GRAPH + "me/accounts?" + q, {"Authorization": "Bearer " + tok})["data"] if p["id"] in me["page_ids"]), None)
        ig = (page or {}).get("instagram_business_account") or {}
        if not page or ig.get("username") != me["instagram"]: raise ApiError("the Python for AI Page and Instagram account were not found")
        self.page, self.ig, self.tok = page["id"], ig["id"], page["access_token"]; self.h = {"Authorization": "Bearer " + self.tok}

    def get(self, path, **p): return http("GET", GRAPH + path + "?" + urllib.parse.urlencode(p), self.h)

    def post(self, path, **p): return http("POST", GRAPH + path, self.h, p)

    def put(self, url, file):
        b = Path(file).read_bytes(); r = http("POST", url, {"Authorization": "OAuth " + self.tok, "offset": "0", "file_size": str(len(b)), "Content-Type": "application/octet-stream"}, b)
        if r.get("success") is False: raise ApiError("Meta did not accept the file")

    # Instagram: prepare() makes nothing public; publish() does.
    def ig_prepare(self, file, caption, wait=20):
        c = self.post(self.ig + "/media", media_type="REELS", upload_type="resumable", caption=caption, share_to_feed="true", thumb_offset="1200")["id"]
        self.put(f"{RU}ig-api-upload/v27.0/{c}", file)
        for _ in range(40):
            s = self.get(c, fields="status_code")["status_code"]
            if s == "FINISHED": return c
            if s in ("ERROR", "EXPIRED"): raise ApiError("Instagram could not process the video")
            time.sleep(wait)
        raise ApiError("Instagram is still processing the video")

    def ig_publish(self, c): return self.get(self.post(self.ig + "/media_publish", creation_id=c)["id"], fields="permalink")["permalink"]

    def fb_reel_prepare(self, file):
        v = self.post(self.page + "/video_reels", upload_phase="start")["video_id"]; self.put(f"{RU}video-upload/v27.0/{v}", file); return v

    def fb_reel_publish(self, v, text):
        self.post(self.page + "/video_reels", upload_phase="finish", video_id=v, video_state="PUBLISHED", description=text); return f"https://www.facebook.com/reel/{v}"

    def fb_video(self, file, title, text):
        """The full video, sent in parts, published when the last part is in."""
        size = Path(file).stat().st_size; path = self.page + "/videos"; s = self.post(path, upload_phase="start", file_size=size)
        a, z = int(s["start_offset"]), int(s["end_offset"])
        with open(file, "rb") as f:
            while a < z:
                f.seek(a); part = f.read(z - a); b = "----pfa7d1c"
                body = b"".join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in (("upload_phase", "transfer"), ("upload_session_id", s["upload_session_id"]), ("start_offset", a)))
                body += f'--{b}\r\nContent-Disposition: form-data; name="video_file_chunk"; filename="part.mp4"\r\nContent-Type: video/mp4\r\n\r\n'.encode() + part + f"\r\n--{b}--\r\n".encode()
                r = http("POST", GRAPH.replace("graph.", "graph-video.") + path, {**self.h, "Content-Type": "multipart/form-data; boundary=" + b}, body); a, z = int(r["start_offset"]), int(r["end_offset"])
        self.post(path, upload_phase="finish", upload_session_id=s["upload_session_id"], title=title, description=text)
        return f"https://www.facebook.com/{self.page}/videos/{s['video_id']}"

    def recent(self, platform):
        """[(first words, link)] of the newest posts, to find one that went out before a crash."""
        if platform == "instagram": return [(p.get("caption", ""), p["permalink"]) for p in self.get(self.ig + "/media", fields="caption,permalink", limit=20)["data"]]
        return [(p.get("description", ""), "https://www.facebook.com" + p["permalink_url"]) for e in ("video_reels", "videos") for p in self.get(f"{self.page}/{e}", fields="description,permalink_url", limit=20).get("data", [])]


def drive_files():
    import drive
    tok = drive.token(); f = drive.folder(tok)
    return tok, {x["name"]: x["id"] for x in drive.find(tok, f"'{f}' in parents and trashed=false")}


def drive_get(tok, fid, out):
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://www.googleapis.com/drive/v3/files/{fid}?alt=media", headers={"Authorization": "Bearer " + tok}), timeout=900) as r, open(out, "wb") as f:
            while b := r.read(1 << 20): f.write(b)
    except urllib.error.HTTPError as e: raise ApiError(f"Drive answered {e.code}", e.code) from None
    return out


def telegram(text):
    t, c = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if t and c:
        try: urllib.request.urlopen(f"https://api.telegram.org/bot{t}/sendMessage", urllib.parse.urlencode({"chat_id": c, "text": text[:4000], "disable_web_page_preview": "true"}).encode(), timeout=30)
        except (urllib.error.URLError, TimeoutError): print("Telegram message could not be sent")
