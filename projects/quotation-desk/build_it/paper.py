"""The paper, ready to use:  paper.make("Zoya", rows, total)  gives a PDF as bytes. Change SHOP and TERMS."""
from datetime import date, timedelta
from pathlib import Path

from fpdf import FPDF

SHOP, ADDRESS = "Demo Kapda Ghar", "12 Sample Road, near the clock tower"
TERMS = ["Valid for 10 days.", "Half of the amount with the order, the rest at delivery.", "Taxes are not included."]
F, DAYS = Path(__file__).resolve().parent / "fonts", 10


def rupees(n):
    """25200 -> ₹25,200 and 125000 -> ₹1,25,000"""
    s, n = str(n)[-3:], str(n)[:-3]
    while n:
        s, n = n[-2:] + "," + s, n[:-2]
    return "₹" + s


def make(name, rows, total):
    p = FPDF(format="A4")
    p.set_margins(18, 18, 18)
    p.add_font("Noto", "", F / "NotoSans_400Regular.ttf")
    p.add_font("Noto", "B", F / "NotoSans_700Bold.ttf")
    p.add_font("Hindi", "", F / "NotoSansDevanagari_400Regular.ttf")
    p.add_font("Hindi", "B", F / "NotoSansDevanagari_400Regular.ttf")
    p.set_fallback_fonts(["Hindi"], exact_match=False)
    p.set_text_shaping(True)
    p.add_page()

    def line(text, size=11, style="", grey=30, align="L", h=7):
        p.set_font("Noto", style, size)
        p.set_text_color(grey)
        p.multi_cell(0, h, text, align=align, new_x="LMARGIN", new_y="NEXT")
    line(SHOP, 22, "B", h=10)
    line(ADDRESS, 10, grey=110)
    p.ln(8)
    line("Quotation", 17, "B", h=10)
    line(f"For: {name or 'our customer'}\nDate: {date.today():%d %B %Y}\nValid until: {date.today() + timedelta(DAYS):%d %B %Y}")
    p.ln(5)
    p.set_font("Noto", "", 12)
    with p.table(col_widths=(50, 30, 24, 32, 38), text_align=("LEFT", "LEFT", "RIGHT", "RIGHT", "RIGHT"), line_height=8, borders_layout="HORIZONTAL_LINES", padding=1) as t:
        t.row(("Product", "Size", "Pieces", "Each", "Amount"))
        for product, size, pieces, each, amount in rows:
            t.row((str(product), str(size), str(pieces), rupees(each), rupees(amount)))
    p.ln(4)
    line(f"Total  {rupees(total)}", 18, "B", align="R", h=10)
    p.ln(10)
    for x in TERMS:
        line(x, 10, grey=110, h=6)
    return bytes(p.output())


if __name__ == "__main__":
    Path("quotation.pdf").write_bytes(make("Zoya", [["kurta", "M", 20, 420, 8400], ["kurta", "L", 40, 420, 16800]], 25200))
    print("quotation.pdf is ready")
