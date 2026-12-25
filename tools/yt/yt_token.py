"""Shared helper: returns a fresh YouTube access token inside GitHub Actions.
Needs env YT_CLIENT_ID and YT_CLIENT_SECRET; reads tools/yt/yt_refresh.enc."""
import json, os, subprocess, urllib.parse, urllib.request
from pathlib import Path


def access_token():
    enc = Path(__file__).with_name("yt_refresh.enc").read_bytes()
    rt = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-a",
                         "-pass", "env:YT_CLIENT_SECRET"], input=enc, capture_output=True,
                        check=True).stdout.decode().strip()
    data = urllib.parse.urlencode({"client_id": os.environ["YT_CLIENT_ID"],
                                   "client_secret": os.environ["YT_CLIENT_SECRET"],
                                   "refresh_token": rt, "grant_type": "refresh_token"}).encode()
    return json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", data, timeout=30))["access_token"]
