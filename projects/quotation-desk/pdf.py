"""The quotation as a PDF, one clean page. The fonts lie in the folder fonts, so the rupee sign and Hindi or Bengali names look right on every computer."""
import unicodedata
from functools import cache
from pathlib import Path

from fontTools.ttLib import TTFont
from fpdf import FPDF

import quote
import shop

F, C = Path(__file__).with_name("fonts"), shop.CLIENT
BLUE, GREY = (22, 58, 107), (95, 107, 125)


@cache
def letters():
    return {c for f in F.glob("*_400Regular.ttf") for c in TTFont(f).getBestCmap()}


def clean(t):
    """Takes smileys out. A letter that no font knows is an error: otherwise it would be missing in the PDF, and nobody is told."""
    t = "".join(c for c in t if ord(c) in letters() or unicodedata.category(c) not in ("So", "Sk", "Cf", "Mn", "Cn"))
    if no := {c for c in t if ord(c) not in letters() and not c.isspace()}:
        raise ValueError(f"The PDF has no font for these letters: {' '.join(sorted(no))}. Write them in English letters.")
    return " ".join(t.split())


def make(d):
    d = {**d, "name": clean(d["name"]), "needed_by": clean(d["needed_by"]), "rows": [{**r, "detail": clean(r["detail"])} for r in d["rows"]]}
    p = FPDF(format="A4")
    p.set_margins(18, 16, 18)
    p.set_auto_page_break(True, 18)
    for style, w in (("", "400Regular"), ("B", "700Bold")):
        p.add_font("Noto", style, F / f"NotoSans_{w}.ttf")
        p.add_font("Hindi", style, F / f"NotoSansDevanagari_{w}.ttf")
        p.add_font("Bengali", style, F / f"NotoSansBengali_{w}.ttf")
    p.set_fallback_fonts(["Hindi", "Bengali"], exact_match=False)
    p.set_text_shaping(True)                                   # joins Hindi and Bengali letters in the right way
    p.set_title(f"Quotation {d['number']}")
    p.add_page()
    line = lambda h, t, size=10, style="", colour=(30, 30, 30), align="L": (p.set_font("Noto", style, size), p.set_text_color(*colour), p.multi_cell(0, h, t, align=align, new_x="LMARGIN", new_y="NEXT"))
    line(9, shop.SHOP, 20, "B", BLUE)
    line(5, "   ".join(x for x in (C.get("address"), C.get("contact")) if x), 9, "", GREY)
    p.ln(6)
    line(8, f"Quotation {d['number']}", 15, "B")
    line(5.5, f"For: {d['name']}\nDate: {quote.day(d['sent'] or d['created'])}\nValid until: {quote.day(d['valid_until'])}" + (f"\nNeeded: {d['needed_by']}" if d["needed_by"] else ""), 10.5)
    p.ln(4)
    p.set_font("Noto", "", 10)
    p.set_draw_color(205, 213, 224)
    with p.table(col_widths=(46, 62, 18, 24, 28), text_align=("LEFT", "LEFT", "RIGHT", "RIGHT", "RIGHT"), line_height=7, borders_layout="HORIZONTAL_LINES", padding=(1, 2)) as t:
        t.row(("Product", "Details", "Pieces", "Price", "Amount"))
        for r in d["rows"]:
            t.row((r["product"], r["detail"], str(r["qty"]), quote.money(r["price"]), quote.money(r["amount"])))
    p.ln(3)
    for name, x in (("Goods", d["goods"]), ("Discount", -d["discount"]), ("Delivery", d["delivery"])):
        if x or name == "Goods":
            line(6, f"{name}:   {quote.money(x)}", 10.5, align="R")
    if not d["delivery"]:
        line(6, "Delivery:   free", 10.5, align="R")
    line(10, f"Total:   {quote.money(d['total'])}", 15, "B", BLUE, "R")
    p.ln(5)
    for t in C.get("terms", []):
        line(5.5, "•  " + t, 9.5, "", GREY)
    p.ln(5)
    line(6, "To order, please answer this mail with: yes.", 10.5, "B")
    return bytes(p.output())
