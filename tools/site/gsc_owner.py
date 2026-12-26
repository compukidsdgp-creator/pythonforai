"""Lets the owner's robot account prove that it looks after pythonforai.in (approved by the owner on 26 Dec 2026).
Search Console's "Add user" rejects new robot accounts ("email not found"), so the account uses Google's Site Verification API instead.

    python3 tools/site/gsc_owner.py file      ask Google for the proof file and put it in website/ (publish it next)
    python3 tools/site/gsc_owner.py confirm   ask Google to check the file, then add the website to the account's Search Console
Needs env GSC_SERVICE_ACCOUNT_JSON. Never prints the key or the account name."""
import hashlib, json, os, re, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

WEB = Path(__file__).resolve().parents[2] / "website"
SITE = "https://pythonforai.in/"
API = "https://www.googleapis.com/siteVerification/v1/"
WHAT = {"site": {"type": "SITE", "identifier": SITE}}


class Stop(Exception): pass


def token():
    raw = os.environ.get("GSC_SERVICE_ACCOUNT_JSON", "").strip()
    if not raw: raise Stop("the secret GSC_SERVICE_ACCOUNT_JSON has not been added yet")
    try: info = json.loads(raw)
    except ValueError: raise Stop("the secret is not the complete JSON file: copy everything, from { to }") from None
    from google.auth.transport.requests import Request
    from google.oauth2 import service_account
    try:
        c = service_account.Credentials.from_service_account_info(info, scopes=["https://www.googleapis.com/auth/siteverification", "https://www.googleapis.com/auth/webmasters"]); c.refresh(Request())
    except Exception as e: raise Stop(f"Google did not accept the key ({type(e).__name__})") from None
    return c.token


def call(method, url, tok, body=None):
    r = urllib.request.Request(url, json.dumps(body).encode() if body else (b"" if method == "PUT" else None), {"Authorization": "Bearer " + tok, "Content-Type": "application/json"}, method=method)
    try:
        with urllib.request.urlopen(r, timeout=60) as x: t = x.read(); return json.loads(t) if t.strip() else {}
    except urllib.error.HTTPError as e:
        t = e.read().decode("utf-8", "ignore")
        if "SERVICE_DISABLED" in t or "accessNotConfigured" in t:
            raise Stop(("the Site Verification API" if "siteVerification" in url else "the Search Console API") + " is not switched on in the Google Cloud project") from None
        raise Stop(f"Google answered {e.code} at {'the ownership check' if 'siteVerification' in url else 'Search Console'}") from None


def proof(web, tok, ask=call):
    name = ask("POST", API + "token", tok, {**WHAT, "verificationMethod": "FILE"})["token"]
    if not re.fullmatch(r"google[0-9a-f]{8,32}\.html", name): raise Stop("Google sent an unexpected file name")
    b = f"google-site-verification: {name}".encode(); (web / name).write_bytes(b)
    k = json.loads((web / "known.json").read_text()); h = hashlib.sha256(b).hexdigest()
    if h not in k.setdefault(name, []): k[name].append(h)
    (web / "known.json").write_text(json.dumps(k, indent=1, sort_keys=True)); return name


def confirm(tok, ask=call):
    ask("POST", API + "webResource?verificationMethod=FILE", tok, WHAT)
    ask("PUT", "https://www.googleapis.com/webmasters/v3/sites/" + urllib.parse.quote(SITE, safe=""), tok)


if __name__ == "__main__":
    try:
        if sys.argv[1:] == ["file"]: proof(WEB, token()); print("Proof file is ready")
        elif sys.argv[1:] == ["confirm"]: confirm(token()); print("Google confirmed the robot account for pythonforai.in")
        else: raise Stop("usage: gsc_owner.py file | confirm")
    except Stop as e: sys.exit(f"Not done: {e}")
