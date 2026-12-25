"""Read-only check of the Meta (Facebook + Instagram) token. It never posts.

Needs env META_PAGE_TOKEN (the system-user token) and, optionally,
TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID. Finds the Page and its linked Instagram
account by itself, so no IDs have to be stored by hand.
Run with --quiet to send a Telegram message only when something is wrong.
"""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

GRAPH = "https://graph.facebook.com/"
ACCOUNT = json.loads((Path(__file__).resolve().parents[2] / "posting/meta.json").read_text(encoding="utf-8"))
PAGE_IDS, IG_HANDLE = ACCOUNT["page_ids"], ACCOUNT["instagram"]     # matched by ID, so renaming the Page is safe
NEEDED = ["pages_show_list", "pages_read_engagement", "pages_manage_posts",
          "instagram_basic", "instagram_content_publish"]
LATER = ["pages_manage_engagement", "instagram_manage_comments"]


class MetaError(Exception):
    pass


def get(path, token, **params):
    """GET one Graph API path. Errors carry Meta's code only, never the URL or token."""
    req = urllib.request.Request(GRAPH + path + "?" + urllib.parse.urlencode(params),
                                 headers={"Authorization": "Bearer " + token})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            err = json.loads(e.read()).get("error", {})
        except ValueError:
            err = {}
        raise MetaError(f"{path.split('/')[-1]}: HTTP {e.code}, Meta code {err.get('code')}") from None
    except urllib.error.URLError:
        raise MetaError("could not reach Meta") from None


def check(token, fetch=get, now=None):
    """Returns (problems, notes)."""
    problems, notes = [], []
    info = fetch("debug_token", token, input_token=token)["data"]
    if not info.get("is_valid"):
        return ["The token is not valid. Generate a new one."], notes
    exp = info.get("expires_at", 0)
    if exp:
        days = int((exp - (time.time() if now is None else now)) // 86400)
        notes.append(f"Token expires in {days} days")
        if days <= 7:
            problems.append(f"The token expires in {days} days. Generate one with expiry Never.")
    else:
        notes.append("Token has no expiry")
    scopes = set(info.get("scopes", []))
    missing = [s for s in NEEDED if s not in scopes]
    if missing:
        problems.append("Missing permissions: " + ", ".join(missing))
    later = [s for s in LATER if s not in scopes]
    if later:
        notes.append("Not granted (only for comment replies): " + ", ".join(later))

    pages = fetch("me/accounts", token, limit=100,
                  fields="id,name,tasks,instagram_business_account{id,username}").get("data", [])
    page = next((p for p in pages if p["id"] in PAGE_IDS), None)
    if not page:
        problems.append("The Python for AI Page is not assigned to the system user.")
        return problems, notes
    notes.append("Page found: " + page["name"])
    others = len(pages) - 1
    if others:
        problems.append(f"The token can also reach {others} other Page(s). Remove them from the system user.")
    if "CREATE_CONTENT" not in page.get("tasks", []):
        problems.append("The system user cannot create content on the Page. Give it full control.")
    ig = page.get("instagram_business_account")
    if not ig:
        problems.append("No professional Instagram account is linked to the Page.")
        return problems, notes
    notes.append("Instagram found: @" + ig.get("username", "?"))
    if ig.get("username") != IG_HANDLE:
        problems.append(f"The linked Instagram account is not @{IG_HANDLE}.")
        return problems, notes
    lim = fetch(ig["id"] + "/content_publishing_limit", token, fields="config,quota_usage")["data"][0]
    notes.append(f"Instagram publishing quota: {lim.get('quota_usage', 0)} of "
                 f"{lim.get('config', {}).get('quota_total', '?')} used")
    return problems, notes


def telegram(text):
    tg, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if not (tg and chat):
        return
    try:
        urllib.request.urlopen(f"https://api.telegram.org/bot{tg}/sendMessage",
                               urllib.parse.urlencode({"chat_id": chat, "text": text}).encode(), timeout=30)
    except urllib.error.URLError:
        print("Telegram message could not be sent.")


def main():
    quiet = "--quiet" in sys.argv
    token = os.environ.get("META_PAGE_TOKEN", "").strip()
    if not token:
        print("META_PAGE_TOKEN is not set yet.")
        return 0 if quiet else 1
    try:
        problems, notes = check(token)
    except MetaError as e:
        problems, notes = [str(e)], []
    except Exception as e:
        problems, notes = ["Unexpected answer from Meta: " + type(e).__name__], []
    text = "\n".join([f"Python for AI: Meta check {'FAILED' if problems else 'passed'}"]
                     + ["✗ " + p for p in problems] + ["✓ " + n for n in notes])
    print(text)
    if problems or not quiet:
        telegram(text)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
