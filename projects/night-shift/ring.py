"""Rings the same bell as cron-job.org: one POST request to GitHub. Use it to test your token before you set up the real clock.
    python ring.py owner/repo night-shift.yml           ring once, and see how fast GitHub answers
    python ring.py owner/repo night-shift.yml --line    print the line to paste into cron-job.org (every day at 06:07)
The token comes from the environment variable GH_TOKEN and is never printed, except inside --line, where you need it."""
import json, os, re, sys, time, urllib.error, urllib.request
from datetime import datetime, timezone

API = "https://api.github.com"
HELP = {401: "GitHub does not know this token. It is wrong or has expired.",
        403: "The token may not do this. Give it “Actions: Read and write” for this repository.",
        404: "Repository or file name is wrong, or the token has no access to this repository.",
        422: "Wrong branch name, or the workflow has no “workflow_dispatch:” line."}


def request(repo, workflow, token, branch="main"):
    """The one request that starts a workflow."""
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo) or not re.fullmatch(r"[\w.-]+\.ya?ml", workflow):
        raise ValueError("Use owner/repo and the file name, for example: asha/my-repo night-shift.yml")
    return urllib.request.Request(f"{API}/repos/{repo}/actions/workflows/{workflow}/dispatches", json.dumps({"ref": branch}).encode(),
                                  {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json", "Content-Type": "application/json", "User-Agent": "night-shift"})


def line(repo, workflow, token="YOUR_TOKEN", branch="main", when="7 6 * * *"):
    """The same request as one crontab line, ready for “Import from cURL”."""
    r = request(repo, workflow, token, branch)
    heads = " ".join(f"-H '{k}: {v}'" for k, v in (("Authorization", f"Bearer {token}"), ("Accept", "application/vnd.github+json"), ("Content-Type", "application/json")))
    return f"{when} curl -X POST {heads} -d '{r.data.decode()}' {r.full_url}"


def ring(repo, workflow, token, branch="main", opener=urllib.request.urlopen):
    """(True, "") or (False, a sentence that says what to fix)."""
    try:
        with opener(request(repo, workflow, token, branch), timeout=30) as r:
            return r.status in (200, 204), ""
    except urllib.error.HTTPError as e:
        return False, f"Error {e.code}. " + HELP.get(e.code, "Look at the workflow file and try again.")
    except (urllib.error.URLError, TimeoutError):
        return False, "GitHub could not be reached."


def started(repo, workflow, token, after, opener=urllib.request.urlopen, wait=90):
    """Seconds until the new run appears, or None."""
    url, end = f"{API}/repos/{repo}/actions/workflows/{workflow}/runs?event=workflow_dispatch&per_page=1", time.time() + wait
    while time.time() < end:
        with opener(urllib.request.Request(url, headers={"Authorization": f"Bearer {token}", "User-Agent": "night-shift"}), timeout=30) as r:
            runs = json.load(r)["workflow_runs"]
        if runs:
            born = datetime.fromisoformat(runs[0]["created_at"].replace("Z", "+00:00")).timestamp()
            if born >= int(after):
                return max(0, born - after)
        time.sleep(2)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    repo, workflow, token = sys.argv[1], sys.argv[2], os.environ.get("GH_TOKEN", "").strip()
    if "--line" in sys.argv:
        print(line(repo, workflow, token or "YOUR_TOKEN"))
        sys.exit()
    if not token:
        sys.exit("Set GH_TOKEN first.")
    t = datetime.now(timezone.utc).timestamp()
    ok, why = ring(repo, workflow, token)
    if not ok:
        sys.exit(why)
    s = started(repo, workflow, token, t)
    print("The bell rang.", f"GitHub created the run {s:.0f} second(s) later." if s is not None else "The run did not appear yet: look in the Actions tab.")
