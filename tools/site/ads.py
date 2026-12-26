"""Saves the AdSense settings into website/ (ads.js and ads.txt), ready for publish.py.
Env: ADS_ON (yes | no), ADS_CLIENT (pub- and 16 digits), ADS_UNIT (10 digits, optional). Used by the "Admin: save" workflow."""
import hashlib, json, os, re, sys
from pathlib import Path

WEB = Path(__file__).resolve().parents[2] / "website"
MARK = re.compile(r"/\*ADS\*/(.*?)/\*/ADS\*/", re.S)


def read(web=WEB): return json.loads(MARK.search((web / "assets/js/ads.js").read_text(encoding="utf-8")).group(1))


def save(web, on, client, unit=""):
    client = client.strip().removeprefix("ca-"); unit = unit.strip()
    if client and not re.fullmatch(r"pub-\d{16}", client): raise ValueError("the publisher ID must be pub- and 16 digits")
    if unit and not re.fullmatch(r"\d{10}", unit): raise ValueError("the ad unit ID must be 10 digits")
    if on and not client: raise ValueError("add the publisher ID first")
    f, known = web / "assets/js/ads.js", json.loads((web / "known.json").read_text())
    new = "/*ADS*/" + json.dumps({"on": on, "client": client, "unit": unit}, separators=(",", ":")) + "/*/ADS*/"
    files = {"assets/js/ads.js": MARK.sub(lambda m: new, f.read_text(encoding="utf-8")).encode()}
    if client: files["ads.txt"] = f"google.com, {client}, DIRECT, f08c47fec0942fa0\n".encode()      # stays when ads are paused
    for n, b in files.items():
        (web / n).write_bytes(b); h = hashlib.sha256(b).hexdigest()
        if h not in known.setdefault(n, []): known[n].append(h)
    (web / "known.json").write_text(json.dumps(known, indent=1, sort_keys=True))


if __name__ == "__main__":
    e = os.environ
    try: save(WEB, e["ADS_ON"] == "yes", e.get("ADS_CLIENT", ""), e.get("ADS_UNIT", ""))
    except ValueError as x: sys.exit(f"Not changed: {x}")
    print("Ads are", "on" if read()["on"] else "off")
