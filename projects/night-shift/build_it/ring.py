"""The bell: one request to GitHub, and the night watch wakes up. cron-job.org sends the same request every morning.
  python ring.py you/your-repo            rings once. It asks for your token, and you do not see it while you paste it
  python ring.py you/your-repo --line     prints the line for cron-job.org, Import from cURL. Write your token into it there, not here"""
import getpass
import os
import re
import sys
import time
from datetime import datetime

import requests

API = "https://api.github.com/repos"
WHY = {401: "GitHub does not know this token. It is wrong or too old.",
       403: "This token may not ring. Permissions, Actions: Read and write.",
       404: "The name is wrong, or the token is not for this repository. Is the file .github/workflows/night.yml there?",
       422: "No bell in the file: the line workflow_dispatch is missing. Or your branch has another name than main."}


def line(repo, file="night.yml"):
    heads = " ".join(f"-H '{h}'" for h in ("Authorization: Bearer YOUR_TOKEN", "Accept: application/vnd.github+json", "Content-Type: application/json"))
    return f"""curl -X POST {heads} -d '{{"ref":"main"}}' {API}/{repo}/actions/workflows/{file}/dispatches"""


def ring(repo, token, file="night.yml"):
    """Rings, then waits until GitHub has made the run. Gives the seconds."""
    me = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"}
    begin = time.time()
    try:
        r = requests.post(f"{API}/{repo}/actions/workflows/{file}/dispatches", headers=me, json={"ref": "main"}, timeout=30)
    except requests.RequestException:
        raise SystemExit("No internet, or GitHub does not answer.")
    if not r.ok:
        raise SystemExit(f"Error {r.status_code}. " + WHY.get(r.status_code, "Look at the file night.yml, and try again."))
    clock = datetime.strptime(r.headers["Date"], "%a, %d %b %Y %H:%M:%S GMT")                     # GitHub's own clock, ours can be wrong
    while time.time() - begin < 60:
        runs = requests.get(f"{API}/{repo}/actions/workflows/{file}/runs", params=dict(event="workflow_dispatch", per_page=1), headers=me, timeout=30).json().get("workflow_runs")
        if runs and (datetime.strptime(runs[0]["created_at"], "%Y-%m-%dT%H:%M:%SZ") - clock).total_seconds() >= -2:
            return time.time() - begin
        time.sleep(1)


if __name__ == "__main__":
    if len(sys.argv) < 2 or not re.fullmatch(r"[\w.-]+/[\w.-]+", sys.argv[1]):
        raise SystemExit(__doc__)
    file = next((a for a in sys.argv[2:] if a.endswith(".yml")), "night.yml")
    if "--line" in sys.argv:
        raise SystemExit(print(line(sys.argv[1], file)))
    s = ring(sys.argv[1], (os.environ.get("GH_TOKEN") or getpass.getpass("Paste your token, then Enter: ")).strip(), file)
    print(f"The bell rang. GitHub woke up after {s:.0f} seconds." if s else "The bell rang. Look at the page Actions: the run is not there yet.")
