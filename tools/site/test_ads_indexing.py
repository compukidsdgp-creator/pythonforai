import importlib.util, json, shutil
from pathlib import Path
import pytest
H = Path(__file__).parent
def mod(n): s = importlib.util.spec_from_file_location("pfa_" + n, H / f"{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
ads, ix, pub = mod("ads"), mod("indexing"), mod("publish")
W = H.parents[1] / "website"; ID = "pub-1234567890123456"


@pytest.fixture
def web(tmp_path): shutil.copytree(W, tmp_path / "website"); return tmp_path / "website"


def test_ads_on_and_off(web):
    ads.save(web, True, "ca-" + ID, "1234567890"); assert ads.read(web) == {"on": True, "client": ID, "unit": "1234567890"}
    assert (web / "ads.txt").read_text() == f"google.com, {ID}, DIRECT, f08c47fec0942fa0\n"
    k = json.loads((web / "known.json").read_text()); assert all(pub.sha((web / n).read_bytes()) in k[n] for n in ("ads.txt", "assets/js/ads.js"))
    ads.save(web, False, ID); assert ads.read(web)["on"] is False and (web / "ads.txt").exists()


@pytest.mark.parametrize("a", [(True, "", ""), (True, "pub-12", ""), (True, ID, "12"), (True, 'pub-1234567890123456";alert(1)', "")])
def test_ads_refuse_bad_ids(web, a):
    with pytest.raises(ValueError): ads.save(web, *a)


def test_every_page_loads_the_ad_file_once():
    for f in W.glob("[!g]*.html"): assert f.read_text(encoding="utf-8").count("assets/js/ads.js") == 1, f.name


def test_indexnow_sends_only_new_pages(tmp_path):
    calls = []
    def call(m, u, tok=None, body=None): calls.append((m, body)); return ix.KEY
    a = {ix.SITE + "/": "2026-12-26", ix.SITE + "/blog.html": "2026-12-26"}
    assert ix.indexnow(tmp_path, a, call) == 2 and ix.indexnow(tmp_path, a, call) == 0
    assert ix.indexnow(tmp_path, a | {ix.SITE + "/new.html": "2026-12-27"}, call) == 1 and calls[-1][1]["urlList"] == [ix.SITE + "/new.html"]
    with pytest.raises(ValueError): ix.indexnow(tmp_path / "x", a, lambda *a, **k: "404 page")


def test_key_file_matches(): assert (W / f"{ix.KEY}.txt").read_text() == ix.KEY


def test_google_states(tmp_path):
    u = {ix.SITE + "/": "2026-12-26"}; assert ix.google(tmp_path, u, None)["google"] == "off"
    def call(m, url, tok=None, body=None):
        if url == ix.SC: return json.dumps({"siteEntry": [{"siteUrl": "sc-domain:pythonforai.in", "permissionLevel": "siteFullUser"}]})
        if "index:inspect" in url: return json.dumps({"inspectionResult": {"indexStatusResult": {"verdict": "PASS", "coverageState": "Submitted and indexed", "lastCrawlTime": "2026-12-20T01:00:00Z"}}})
        return ""
    r = ix.google(tmp_path, u, "t", call); assert r["google"] == "ok" and r["pages"][ix.SITE + "/"]["ok"] and r["sitemap_sent"]
    assert ix.google(tmp_path, u, "t", lambda *a, **k: '{"siteEntry":[]}')["google"] == "error"


def test_robot_account_proves_ownership(web):
    own, calls = mod("gsc_owner"), []
    def ask(m, u, t, body=None): calls.append((m, u)); return {"token": "google0123456789abcdef.html"}
    n = own.proof(web, "t", ask); f = web / n; assert f.read_text() == "google-site-verification: " + n
    assert pub.sha(f.read_bytes()) in json.loads((web / "known.json").read_text())[n]
    own.confirm("t", ask); assert calls[1][1].endswith("webResource?verificationMethod=FILE") and calls[2] == ("PUT", "https://www.googleapis.com/webmasters/v3/sites/https%3A%2F%2Fpythonforai.in%2F")
    with pytest.raises(own.Stop): own.proof(web, "t", lambda *a: {"token": "../index.html"})
