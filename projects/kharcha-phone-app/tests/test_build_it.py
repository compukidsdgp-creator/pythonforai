"""The student's way: every step file becomes index.html, is used like a person would use it, and is judged by check_me.html."""
import functools
import http.server
import shutil
import threading
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

KIT = Path(__file__).resolve().parents[1] / "build_it"
STEPS = {"step1_screen": 1, "step2_adds": 3, "step3_list": 4, "step4_remembers": 5, "step5_looks_good": 6, "step6_challenge": 7}


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


@pytest.fixture
def site(tmp_path):
    shutil.copytree(KIT, tmp_path / "s")
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(tmp_path / "s")))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield tmp_path / "s", f"http://127.0.0.1:{server.server_port}", server
    server.shutdown()


@pytest.fixture(params=["Pixel 7", "iPhone 13"])
def page(request):
    with sync_playwright() as p:
        b = p.chromium.launch()
        c = b.new_context(**{k: v for k, v in p.devices[request.param].items() if k != "default_browser_type"})
        yield c.new_page()
        b.close()


def put(folder, step): shutil.copy(folder / "steps" / f"{step}.html", folder / "index.html")


@pytest.mark.parametrize("step", STEPS)
def test_check_me_counts_every_step(site, page, step):
    folder, url, _ = site
    put(folder, step)
    page.goto(url + "/check_me.html")
    page.wait_for_function("document.querySelectorAll('div.c').length === 7")
    assert page.inner_text("#score") == f"{STEPS[step]} of 7", page.inner_text("#out")
    assert page.locator("div.c.no small").count() == 7 - STEPS[step]


def test_check_me_keeps_the_entries_of_the_student(site, page):
    folder, url, _ = site
    put(folder, "step5_looks_good")
    page.goto(url + "/index.html")
    page.fill("#amount", "120")
    page.click("button")
    page.goto(url + "/check_me.html")
    page.wait_for_function("!document.querySelector('iframe')")
    page.goto(url + "/index.html")
    assert page.inner_text("#total") == "120" and page.locator("li").count() == 1


def test_step3_forgets_and_step4_remembers(site, page):
    folder, url, _ = site
    for step, kept in (("step3_list", "0"), ("step4_remembers", "45")):
        put(folder, step)
        page.goto(url + f"/index.html?{step}")
        page.fill("#amount", "45")
        page.click("button")
        assert page.inner_text("#total") == "45"
        page.reload()
        assert page.inner_text("#total") == kept


def test_opens_when_nothing_answers_any_more(site, page):
    folder, url, server = site
    put(folder, "step5_looks_good")
    page.goto(url + "/index.html")
    page.evaluate("navigator.serviceWorker.ready")
    page.fill("#amount", "80")
    page.click("button")
    page.wait_for_timeout(500)
    server.shutdown()
    server.server_close()
    page.context.set_offline(True)
    page.goto(url + "/index.html")
    assert page.inner_text("#total") == "80" and page.evaluate("getComputedStyle(total).textAlign") == "center"


def test_a_change_of_the_file_is_seen_at_once(site, page):
    folder, url, _ = site
    put(folder, "step5_looks_good")
    page.goto(url + "/index.html")
    page.evaluate("navigator.serviceWorker.ready")
    f = folder / "index.html"
    f.write_text(f.read_text(encoding="utf-8").replace(">Add<", ">Save<"), encoding="utf-8")
    page.reload()
    assert page.inner_text("button") == "Save"
