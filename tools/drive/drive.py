"""Private Google Drive storage for finished videos. Standard library only; errors never print tokens.

    python3 tools/drive/drive.py upload <file> <name>     create the file, or replace the one with that name
    python3 tools/drive/drive.py download <name> <file>   get a file, for example the raw screen film of a video (film_<video id>.mp4)
    python3 tools/drive/drive.py list                     count the files

Needs env DRIVE_CLIENT_ID, DRIVE_CLIENT_SECRET, DRIVE_REFRESH_TOKEN. Files stay private to the Drive owner:
nothing here ever changes sharing. IDs and links are not printed, because this repo's logs are public.
"""
import json, os, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

FOLDER = os.environ.get("DRIVE_FOLDER") or "Python for AI videos"
API = "https://www.googleapis.com/drive/v3/files"
UPLOAD = "https://www.googleapis.com/upload/drive/v3/files"
KEYS = ("DRIVE_CLIENT_ID", "DRIVE_CLIENT_SECRET", "DRIVE_REFRESH_TOKEN")
MIME = {".mp4": "video/mp4", ".mp3": "audio/mpeg", ".jpg": "image/jpeg", ".zip": "application/zip"}


class DriveError(Exception):
    pass


def request(url, token=None, data=None, method=None, headers=None):
    h = dict(headers or {})
    if token:
        h["Authorization"] = "Bearer " + token
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data, h, method=method), timeout=600) as r:
            body = r.read()
            return (json.loads(body) if body else {}), r.headers
    except urllib.error.HTTPError as e:
        raise DriveError(f"Google Drive answered HTTP {e.code}") from None
    except (urllib.error.URLError, TimeoutError):
        raise DriveError("could not reach Google Drive") from None


def configured():
    return all(os.environ.get(k, "").strip() for k in KEYS)


def token():
    cid, sec, ref = (os.environ[k].strip() for k in KEYS)
    data = urllib.parse.urlencode({"client_id": cid, "client_secret": sec, "refresh_token": ref,
                                   "grant_type": "refresh_token"}).encode()
    return request("https://oauth2.googleapis.com/token", data=data)[0]["access_token"]


def find(tok, q, req=request):
    out, page = [], None
    while True:
        p = {"q": q, "pageSize": 200, "fields": "nextPageToken,files(id,name,webViewLink,modifiedTime)"}
        if page:
            p["pageToken"] = page
        r = req(API + "?" + urllib.parse.urlencode(p), tok)[0]
        out += r.get("files", [])
        page = r.get("nextPageToken")
        if not page:
            return out


def folder(tok, create=False, req=request):
    kind = "application/vnd.google-apps.folder"
    got = find(tok, f"name='{FOLDER}' and mimeType='{kind}' and trashed=false", req)
    if got:
        return got[0]["id"]
    if not create:
        return None
    body = json.dumps({"name": FOLDER, "mimeType": kind}).encode()
    return req(API + "?fields=id", tok, body, "POST", {"Content-Type": "application/json"})[0]["id"]


def listing(tok, req=request):
    """{file name: view link} for the private folder."""
    f = folder(tok, req=req)
    return {x["name"]: x.get("webViewLink") for x in find(tok, f"'{f}' in parents and trashed=false", req)} if f else {}


def upload(path, name, tok, req=request):
    f, path = folder(tok, create=True, req=req), Path(path)
    old = [x for x in find(tok, f"'{f}' in parents and trashed=false", req) if x["name"] == name]
    meta = {"name": name} if old else {"name": name, "parents": [f]}
    url = (UPLOAD + "/" + old[0]["id"] if old else UPLOAD) + "?uploadType=resumable&fields=id"
    _, h = req(url, tok, json.dumps(meta).encode(), "PATCH" if old else "POST",
               {"Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": MIME[path.suffix]})
    req(h["Location"], None, path.read_bytes(), "PUT", {"Content-Type": MIME[path.suffix]})
    return bool(old)


def download(name, path, tok, req=request, opener=urllib.request.urlopen):
    f = folder(tok, req=req)
    got = [x for x in find(tok, f"'{f}' in parents and trashed=false", req) if x["name"] == name] if f else []
    if not got:
        raise DriveError(f"{name} is not in the private folder")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with opener(urllib.request.Request(f"{API}/{got[0]['id']}?alt=media", headers={"Authorization": "Bearer " + tok}), timeout=600) as r:
            path.write_bytes(r.read())
    except (urllib.error.URLError, TimeoutError):
        raise DriveError("the file could not be downloaded") from None


if __name__ == "__main__":
    if not configured():
        sys.exit("Drive is not set up: add " + ", ".join(KEYS))
    try:
        if sys.argv[1] == "upload":
            print("Replaced in Drive" if upload(sys.argv[2], sys.argv[3], token()) else "Saved to Drive")
        elif sys.argv[1] == "download":
            download(sys.argv[2], sys.argv[3], token())
            print("Downloaded")
        else:
            print(len(listing(token())), "file(s) in the private folder")
    except DriveError as e:
        sys.exit(str(e))
