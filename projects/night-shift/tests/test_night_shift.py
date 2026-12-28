import csv, io, json, sys, threading, urllib.error
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_sites as c, how_late as h, ring as r

SITE = {"name": "Shop", "url": "http://shop.test/", "must_have": "Welcome"}


def answers(*seq):
    """A pretend internet: gives the next answer each time it is asked."""
    todo = list(seq); return lambda url: todo.pop(0) if len(todo) > 1 else todo[0]


@pytest.mark.parametrize("answer, ok, note", [
    ((200, .3, "<h1>Welcome to the shop</h1>"), True, ""), ((200, .3, "WELCOME"), True, ""), ((200, 4.2, "Welcome"), True, "slow"),
    ((404, .1, ""), False, "error 404"), ((500, .1, ""), False, "error 500"), ((0, 20, ""), False, "no answer"),
    ((200, .3, "Domain for sale"), False, "the words “Welcome” are missing")])
def test_one_site(answer, ok, note):
    x = c.check(SITE, answers(answer), 0); assert (x["ok"], x["note"]) == (ok, note)


def test_one_bad_try_is_not_a_problem():
    assert c.check(SITE, answers((0, 1, ""), (200, .2, "Welcome")), 0)["ok"]


def test_a_real_small_server():
    class S(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200 if self.path == "/" else 404); self.end_headers(); self.wfile.write("Welcome – नमस्ते".encode())
        def log_message(self, *a): pass
    s = HTTPServer(("127.0.0.1", 0), S); threading.Thread(target=s.serve_forever, daemon=True).start(); base = f"http://127.0.0.1:{s.server_port}"
    assert c.fetch(base + "/")[0] == 200 and "नमस्ते" in c.fetch(base + "/")[2] and c.fetch(base + "/x")[0] == 404
    s.shutdown(); s.server_close(); assert c.fetch(base + "/")[0] == 0 and c.days_left(base) is None


def test_message_only_when_something_changed(tmp_path, monkeypatch):
    monkeypatch.delenv("BOT_TOKEN", raising=False); (tmp_path / "sites.csv").write_text("name,url,must_have\nShop,http://shop.test/,Welcome\n", encoding="utf-8")
    run = lambda a: c.main(tmp_path, fetch=answers(a), wait=0, days=lambda u: 60)[1]; good, bad = (200, .2, "Welcome"), (500, .2, "")
    assert [run(good), run(bad), run(bad), run(good), run(good)] == [[], ["🔴 Shop: error 500"], [], ["🟢 Shop is back"], []]
    assert len(list(csv.DictReader((tmp_path / "history.csv").open(encoding="utf-8")))) == 5 and "**1 of 1 websites are fine.**" in (tmp_path / "report.md").read_text(encoding="utf-8")


def test_unsent_news_is_sent_again(tmp_path, monkeypatch):
    (tmp_path / "sites.csv").write_text("\ufeffname,url,must_have\nShop,http://shop.test/,Welcome\n", encoding="utf-8"); told = []
    run = lambda ok: (monkeypatch.setattr(c, "telegram", lambda t: told.append(t) or ok), c.main(tmp_path, fetch=answers((500, .2, "")), wait=0, days=lambda u: 60))
    with pytest.raises(SystemExit): run(False)
    assert not (tmp_path / "history.csv").exists(); run(True); run(True); assert len(told) == 2


@pytest.mark.parametrize("url", ["example.com", "https://my shop.com/", "https://", ""])
def test_a_typing_mistake_in_an_address_does_not_stop_the_check(url):
    assert c.fetch(url)[0] == 0


def test_first_day_with_a_broken_site_and_a_certificate():
    row = dict(name="Shop", ok=False, note="no answer", days=None); assert c.news([row], {}) == ["🔴 Shop: no answer"]
    assert c.news([dict(row, ok=True, days=14)], {}) == ["🟡 Shop: the certificate ends in 14 days"] and c.news([dict(row, ok=True, days=13)], {}) == []


def test_the_request_and_the_line():
    q = r.request("asha/my-repo", "night-shift.yml", "example"); assert q.get_method() == "POST" and json.loads(q.data) == {"ref": "main"} and q.full_url.endswith("/repos/asha/my-repo/actions/workflows/night-shift.yml/dispatches")
    s = r.line("asha/my-repo", "night-shift.yml"); assert s.startswith("7 6 * * * curl -X POST ") and "Bearer YOUR_TOKEN" in s and "'{\"ref\": \"main\"}'" in s
    for bad in (("my-repo", "a.yml"), ("a/b", "a.yml; rm"), ("a/b/c", "a.yml")):
        with pytest.raises(ValueError): r.request(*bad, "example")


@pytest.mark.parametrize("code, word", [(401, "expired"), (403, "Read and write"), (404, "no access"), (422, "workflow_dispatch"), (500, "500")])
def test_errors_say_what_to_fix_and_never_show_the_token(code, word):
    def no(*a, **k): raise urllib.error.HTTPError("u", code, "x", {}, io.BytesIO())
    ok, why = r.ring("a/b", "n.yml", "example-token", opener=no); assert not ok and word in why and "example-token" not in why


def test_how_late():
    now = datetime(2026, 12, 28, 18, 0, tzinfo=timezone.utc)
    assert [m for _, m in h.late(["2026-12-27T11:56:12Z", "2026-12-28T14:39:37Z"], "05:23", now)] == [393, 557]
    assert [m for _, m in h.late(["2026-12-26T06:01:00Z", "2026-12-28T06:00:30Z"], "06:00", now)] == [1, None, 0] and h.late([], "06:00", now) == []
    assert [h.words(x) for x in (None, 1, 45, 557)] == ["did not run", "on time", "45 min late", "9 h 17 min late"]


def test_workflow_file():
    t = (Path(c.__file__).parent / "night-shift.yml").read_text(encoding="utf-8"); assert "workflow_dispatch:" in t and "schedule:" not in t and "timeout-minutes" in t and "concurrency:" in t and "secrets.TELEGRAM_BOT_TOKEN" in t
