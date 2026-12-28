"""Takes the real pictures of UPI Shield for its video. First: streamlit run app.py --server.port 8599"""
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
H = dict(empty=520, refund=830, shop=890, money=730)
OUT, S = HERE / "assets/upi_shield", HERE.parent / "projects/upi-shield/samples"
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport=dict(width=860, height=900), device_scale_factor=1.6, color_scheme="dark"); g.goto("http://localhost:8599/?embed_options=dark_theme"); g.wait_for_timeout(2500)
    shot = lambda n: (g.wait_for_timeout(900), g.screenshot(path=str(OUT / f"{n}.jpg"), type="jpeg", quality=86, clip=dict(x=60, y=95, width=740, height=H[n] - 95)))
    shot("empty"); up = g.locator("input[type=file]"); up.nth(0).set_input_files(str(S / "refund.png")); g.wait_for_timeout(1500); shot("refund")
    g.get_by_role("tab", name="Is it my own QR?").click(); g.get_by_label("Your own UPI ID").fill("asha.tea@example"); g.keyboard.press("Enter"); g.wait_for_timeout(700); up.nth(1).set_input_files(str(S / "shop_swapped.png")); g.wait_for_timeout(1500); shot("shop")
    g.get_by_role("tab", name="Did the money come?").click(); up.nth(2).set_input_files(str(S / "statement.csv")); g.wait_for_timeout(900); g.get_by_label("UPI reference number").fill("636599990000"); g.keyboard.press("Enter"); g.get_by_label("Amount in rupees").fill("2500"); g.keyboard.press("Enter"); g.wait_for_timeout(1200); shot("money")
