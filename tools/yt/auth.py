"""One-time YouTube sign-in for the Python for AI channel.

Step 1 (no REDIRECT): sends the Google sign-in link to Telegram.
Step 2 (REDIRECT = the http://localhost:8765/?code=... address): swaps the
one-time code for a refresh token, checks which channel it belongs to, and
saves the token encrypted (key = YT_CLIENT_SECRET) as tools/yt/yt_refresh.enc.
Nothing secret is printed to the public log.
"""
import json, os, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path

CID, CSEC = os.environ["CID"], os.environ["CSEC"]
TG, CHAT = os.environ.get("TG", ""), os.environ.get("CHAT", "")
RED = "http://localhost:8765/"
SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl",
          "https://www.googleapis.com/auth/yt-analytics.readonly"]
OUT = Path(__file__).with_name("yt_refresh.enc")


def tg(text):
    if not TG:
        return
    data = urllib.parse.urlencode({"chat_id": CHAT, "text": text,
                                   "disable_web_page_preview": "true"}).encode()
    urllib.request.urlopen(f"https://api.telegram.org/bot{TG}/sendMessage", data, timeout=30)


def post(url, fields):
    req = urllib.request.Request(url, urllib.parse.urlencode(fields).encode())
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        body = json.loads(e.read() or b"{}")
        print("Google said:", body.get("error"), body.get("error_description"))
        sys.exit(1)


redirect = os.environ.get("REDIRECT", "").strip()
if not redirect:
    link = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({
        "client_id": CID, "redirect_uri": RED, "response_type": "code",
        "scope": " ".join(SCOPES), "access_type": "offline", "prompt": "consent"})
    tg("Python for AI: YouTube sign-in (one time)\n\n1. Open this link and choose the Python for AI channel.\n"
       "2. If Google says the app isn't verified: Advanced > Go to Python for AI Automation.\n"
       "3. Allow access. The page will then fail to load (that's expected).\n"
       "4. Copy the full address from the browser bar (starts with http://localhost:8765) and send it to Claude.\n\n" + link)
    print("Sign-in link sent to Telegram.")
    sys.exit(0)

qs = urllib.parse.parse_qs(urllib.parse.urlparse(redirect).query)
if "code" not in qs:
    print("The address has no code in it:", qs.get("error"))
    sys.exit(1)
tok = post("https://oauth2.googleapis.com/token", {
    "code": qs["code"][0], "client_id": CID, "client_secret": CSEC,
    "redirect_uri": RED, "grant_type": "authorization_code"})
rt = tok.get("refresh_token")
if not rt:
    print("No refresh token returned; run step 1 again.")
    sys.exit(1)
req = urllib.request.Request("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true",
                             headers={"Authorization": "Bearer " + tok["access_token"]})
ch = json.load(urllib.request.urlopen(req, timeout=30)).get("items", [])
title = ch[0]["snippet"]["title"] if ch else "(no channel)"
handle = ch[0]["snippet"].get("customUrl", "") if ch else ""
print("Signed in as channel:", title, handle)
enc = subprocess.run(["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-salt", "-a",
                      "-pass", "env:CSEC"], input=rt.encode(), capture_output=True, check=True).stdout
OUT.write_bytes(enc)
tg(f"YouTube sign-in saved for channel: {title} {handle}")
