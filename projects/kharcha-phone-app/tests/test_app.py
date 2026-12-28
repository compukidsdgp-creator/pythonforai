"""Opens the app in a phone-size browser, like a user: Android and iPhone screens, Indian time."""
import functools
import http.server
import json
import shutil
import threading
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

APP = Path(__file__).resolve().parents[1] / "app"


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


@pytest.fixture(scope="module")
def play():
    with sync_playwright() as p:
        yield p


@pytest.fixture(params=["Pixel 7", "iPhone 13"])
def phone(play, request, tmp_path):
    folder = tmp_path / "site"
    shutil.copytree(APP, folder)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(folder)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    browser = play.chromium.launch()
    screen = {k: v for k, v in play.devices[request.param].items() if k != "default_browser_type"}
    context = browser.new_context(**screen, timezone_id="Asia/Kolkata", locale="en-IN", accept_downloads=True)
    page = context.new_page()
    page.messages, page.folder = [], folder
    page.on("dialog", lambda d: (page.messages.append(d.message), d.accept()))
    page.goto(f"http://127.0.0.1:{server.server_port}/")
    yield page
    browser.close()
    server.shutdown()


def add(page, amount, kind):
    page.fill("#amount", amount)
    page.tap(f"[data-cat={kind}]")


def saved(page):
    page.evaluate("navigator.serviceWorker.ready")
    page.wait_for_function("caches.open('kharcha-v1').then(c => c.keys()).then(k => k.length >= 4)")


def test_add_and_total(phone):
    add(phone, "120", "Food")
    add(phone, "45.50", "Travel")
    assert phone.inner_text("#month") == "₹165.50" and phone.inner_text("#today") == "₹165.50"


def test_zero_and_minus_are_not_saved(phone):
    for wrong in ("", "0", "-5"):
        add(phone, wrong, "Bills")
    assert phone.locator("li").count() == 0


def test_stays_after_closing(phone):
    add(phone, "899", "Bills")
    phone.reload()
    assert phone.inner_text("#month") == "₹899.00"


def test_delete(phone):
    add(phone, "10", "Other")
    phone.locator(".del").tap()
    assert phone.messages == ["Delete ₹10.00?"] and phone.inner_text("#month") == "₹0.00"


def test_last_month_is_not_in_this_month(phone):
    phone.evaluate("""() => { const d = new Date(); d.setDate(0);
        localStorage.setItem('expenses-v1', JSON.stringify([{id: 'old', paise: 50000, cat: 'Food', time: d.getTime()}])) }""")
    phone.reload()
    assert phone.inner_text("#month") == "₹0.00" and phone.locator("li").count() == 1


def test_opens_without_internet(phone):
    add(phone, "60", "Travel")
    saved(phone)
    phone.reload()
    phone.context.set_offline(True)
    phone.reload()
    assert phone.inner_text("#month") == "₹60.00"


def test_new_version_comes_on_the_second_opening(phone):
    """The saved copy opens first. The new copy is fetched behind it and shown next time."""
    saved(phone)
    phone.reload()
    f = phone.folder / "index.html"
    f.write_text(f.read_text(encoding="utf-8").replace("This month", "Spent this month"), encoding="utf-8")
    phone.reload()
    assert phone.locator("text=Spent this month").count() == 0
    phone.wait_for_timeout(500)
    phone.reload()
    assert phone.locator("text=Spent this month").count() == 1


def test_backup_and_restore(phone, tmp_path):
    add(phone, "250", "Food")
    phone.evaluate("navigator.canShare = undefined")          # save as a file instead of the share sheet
    with phone.expect_download() as d:
        phone.tap("#backup")
    f = tmp_path / d.value.suggested_filename
    d.value.save_as(f)
    assert json.loads(f.read_text())[0]["paise"] == 25000
    phone.evaluate("localStorage.clear()")
    phone.reload()
    assert phone.inner_text("#month") == "₹0.00"
    phone.set_input_files("#file", f)
    phone.wait_for_selector("li")
    assert phone.inner_text("#month") == "₹250.00" and phone.messages == ["1 entries restored."]


def test_fits_the_screen(phone):
    add(phone, "9999999", "Bills")
    assert phone.evaluate("document.documentElement.scrollWidth <= innerWidth")


def test_can_be_installed(phone):
    saved(phone)
    errors = phone.context.new_cdp_session(phone).send("Page.getInstallabilityErrors")["installabilityErrors"]
    assert [e["errorId"] for e in errors if e["errorId"] != "in-incognito"] == []
