"""Makes the practice photos of projects/upi-shield/build_it/photos. All names are invented, @example is not a real UPI handle.   python studio/work_notes/upi_photos.py"""
import base64
import sys
from pathlib import Path

import cv2
from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parents[2] / "projects/upi-shield/build_it/photos"
sys.path.insert(0, str(OUT.parent))
SHOP = "upi://pay?pa={}@example&pn=Asha%20Tea%20Stall&cu=INR"
CODE = dict(refund="upi://pay?pa=refund.desk@example&pn=Refund%20Department&am=4999&cu=INR&tn=Scan%20to%20receive%20your%20refund", one=SHOP.format("asha.tea"), two=SHOP.format("quick.cash77"),
            website="https://example.com/pay-your-electricity-bill-now", autopay="upi://mandate?pa=lucky.offer@example&pn=Lucky%20Offer&am=999&cu=INR")


def qr(name, size, style=""):
    m = cv2.copyMakeBorder(cv2.QRCodeEncoder.create().encode(CODE[name]), 3, 3, 3, 3, cv2.BORDER_CONSTANT, value=255)
    b = base64.b64encode(cv2.imencode(".png", cv2.resize(m, None, fx=12, fy=12, interpolation=cv2.INTER_NEAREST))[1].tobytes()).decode()
    return f'<img src="data:image/png;base64,{b}" style="width:{size}px;height:{size}px;display:block;{style}">'


CSS = """<style>*{box-sizing:border-box;margin:0}body{width:810px;height:1200px;font-family:Inter,'Segoe UI',Arial,sans-serif;overflow:hidden;color:#1b2430;position:relative}.pr{position:absolute;z-index:9;bottom:26px;left:0;right:0;text-align:center;font-size:23px;font-weight:600}.pr span{background:#ffffffd9;color:#333;padding:7px 18px;border-radius:9px}
.chat{height:100%;background:#dfe6ee}.top{background:#23405f;color:#fff;padding:34px 40px;display:flex;gap:24px;align-items:center;font-size:36px;font-weight:700}.top i{width:76px;height:76px;border-radius:50%;background:#8aa4c2;display:block}.top small{display:block;font-size:23px;font-weight:400;opacity:.8}
.b{background:#fff;border-radius:26px 26px 26px 6px;margin:34px 90px 0 34px;padding:28px 32px;font-size:33px;line-height:1.42;box-shadow:0 2px 4px #0002}
.wall{height:100%;background:linear-gradient(160deg,#caa27a,#8a5f3c 60%,#5d3c24);display:flex;align-items:center;justify-content:center;position:relative}
.wall:after{content:'';position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(#6b4527,#3e2613)}
.stand{width:610px;height:960px;background:#fffdf7;border-radius:26px;box-shadow:0 30px 60px #0008,0 0 0 9px #ffffff60;text-align:center;padding-top:46px;z-index:2;position:relative}
.stand h1{font-size:62px;color:#7a2e12;letter-spacing:-1px}.stand p{font-size:32px;margin-top:6px;color:#5a4a40}.q{margin:36px auto 0;width:460px;position:relative}.stand b{display:block;font-size:38px;margin-top:30px;color:#7a2e12}
.poster{height:100%;padding:56px 50px;text-align:center}</style>"""
stand = lambda sticker="": f"""<div class="wall"><div class="stand"><h1>Asha Tea Stall</h1><p>Tea, coffee, snacks</p><div class="q">{qr('one', 460)}{sticker}</div><b>Scan and pay</b><p>Thank you, come again!</p></div></div>"""
PAGES = dict(
    refund=f"""<div class="chat"><div class="top"><i></i><div>Refund Department<small>unknown number</small></div></div><div class="b">Dear customer, your refund of <b>Rs 4,999</b> is ready.</div><div class="b" style="width:560px;padding:26px">{qr('refund', 508)}</div><div class="b"><b>Scan to receive your money.</b> Hurry, it is valid for 10 minutes only!</div></div>""",
    shop_1=stand(),
    shop_2=stand(f"""<div style="position:absolute;left:-13px;top:-9px;transform:rotate(-2.2deg);background:#fff;padding:11px;box-shadow:0 5px 14px #0007;border-radius:5px">{qr('two', 462)}</div>"""),
    electricity=f"""<div class="poster" style="background:#fff7d6"><h1 style="font-size:66px;color:#b3261e;line-height:1.1">ELECTRICITY BILL OVERDUE</h1><p style="font-size:36px;margin:24px 0 34px;line-height:1.4">Your power will be cut <b>tonight at 9:30 PM</b>. Scan and update your payment now.</p><div style="width:600px;margin:0 auto;border:8px solid #b3261e">{qr('website', 584)}</div><p style="font-size:30px;margin-top:34px">Last warning. Do not wait.</p></div>""",
    lucky_offer=f"""<div class="poster" style="background:linear-gradient(#5b2a86,#2b124c);color:#fff"><h1 style="font-size:84px;color:#ffd84a;line-height:1.05">YOU WON!</h1><p style="font-size:38px;margin:20px 0 36px;line-height:1.4">Free recharge for one year. Pay only <b>Rs 1</b> today to start.</p><div style="background:#fff;width:620px;padding:16px;margin:0 auto;border-radius:22px">{qr('autopay', 588)}</div><p style="font-size:32px;margin-top:36px">Only 7 places left</p></div>""")


def main():
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        g = b.new_page(viewport=dict(width=810, height=1200))
        for name, html in PAGES.items():
            g.set_content(CSS + html + '<div class="pr"><span>Practice photo. All names are invented.</span></div>')
            g.screenshot(path=str(OUT / f"{name}.png"))
        b.close()
    import photo
    for f in sorted(OUT.glob("*.png")):
        print(f.name, "->", photo.read(f))


main()
