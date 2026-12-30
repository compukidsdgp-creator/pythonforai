"""The invoice and the receipt as a PDF. The fonts lie in the folder fonts, so the rupee sign and Hindi or Bengali names look right on every computer."""
from fpdf import FPDF

import invoice
from letters import F, clean

BLUE, GREY, INK, RED = (22, 58, 107), (95, 107, 125), (30, 30, 30), (190, 40, 40)
UT = ("Chandigarh", "Ladakh", "Lakshadweep", "Andaman and Nicobar Islands", "Dadra and Nagar Haveli and Daman and Diu")


def page(title):
    p = FPDF(format="A4")
    p.set_margins(16, 14, 16)
    p.set_auto_page_break(True, 16)
    for style, w in (("", "400Regular"), ("B", "700Bold")):
        for name, f in (("Noto", "NotoSans"), ("Hindi", "NotoSansDevanagari"), ("Bengali", "NotoSansBengali")):
            p.add_font(name, style, F / f"{f}_{w}.ttf")
    p.set_fallback_fonts(["Hindi", "Bengali"], exact_match=False)
    p.set_text_shaping(True)
    p.set_title(title)
    p.add_page()
    return p


def liner(p):
    return lambda h, t, size=9.5, style="", colour=INK, align="L": (p.set_font("Noto", style, size), p.set_text_color(*colour), p.multi_cell(0, h, t, align=align, new_x="LMARGIN", new_y="NEXT"))


def make(d):
    """A tax invoice, a bill of supply or a plain bill. Everything comes from the saved invoice, nothing from today's settings."""
    m, tax, code, C = invoice.money, d["kind"] == "regular", d["kind"] != "no", d["seller"]
    buyer, address, home = clean(d["buyer"]), clean(d["address"]), d["state"] == C["state"]
    rows = [{**r, "detail": clean(r["detail"])} for r in d["rows"]]
    p = page(d["number"])
    line = liner(p)
    line(9, invoice.KINDS[d["kind"]], 17, "B", BLUE, "R")
    if tax:
        line(4, "ORIGINAL FOR RECIPIENT", 7.5, "", GREY, "R")
    p.set_y(14)
    line(8, C["shop"], 15, "B", BLUE)
    line(5, "\n".join(x for x in (C.get("address"), C.get("contact"), f"GSTIN {C['gstin']}   State {C['state']} ({invoice.STATES[C['state']]})" if code else "") if x), 9, "", GREY)
    if d["kind"] == "composition":
        line(6, "Composition taxable person, not eligible to collect tax on supplies", 9, "B")
    if d["status"] == "cancelled":
        line(8, f"CANCELLED: {clean(d['reason'])}", 12, "B", RED)
    p.ln(4)
    y = p.get_y()
    line(5.4, f"Number: {d['number']}\nDate: {invoice.day(d['day'])}\nOrder: {d['order_number']}" + (f"\nPlace of supply: {d['state']} ({invoice.STATES[d['state']]})\nTax payable on reverse charge: No" if tax else ""))
    end = p.get_y()
    p.set_xy(108, y)
    p.set_font("Noto", "", 9.5)
    p.multi_cell(0, 5.4, f"To: {buyer}" + (f"\n{address}" if address else "") + (f"\n{d['state']} ({invoice.STATES[d['state']]})" if tax else "") + (f"\nGSTIN {d['gstin']}" if d["gstin"] else ""))
    p.set_xy(16, max(end, p.get_y()) + 4)
    p.set_draw_color(205, 213, 224)
    p.set_font("Noto", "", 9)
    off = any(r["discount"] for r in rows)
    head = ["Product", *(["HSN"] if code else []), "Pieces", "Price", *(["Discount"] if off else []), "Taxable value" if tax else "Amount", *(["GST"] if tax else [])]
    wide = [64, *([16] if code else []), 16, 22, *([22] if off else []), 28, *([14] if tax else [])]
    with p.table(col_widths=wide, text_align=["LEFT", *(["LEFT"] if code else []), *["RIGHT"] * (len(head) - 1 - code)], line_height=6, borders_layout="HORIZONTAL_LINES", padding=(1, 1.5)) as t:
        t.row(head)
        for r in rows:
            t.row([r["product"] + (f", {r['detail']}" if r["detail"] else ""), *([r["hsn"]] if code else []), f"{r['qty']} pcs", m(r["price"]), *([m(r["discount"])] if off else []), m(r["taxable"]), *([invoice.percent(r["rate"])] if tax else [])])
    p.ln(3)
    if tax:
        second = "UTGST" if C["state"] in UT else "SGST"
        line(5.6, f"Taxable value:   {m(d['taxable'])}", align="R")
        for rate, taxable in sorted(d["groups"].items()):
            g = invoice.calc([{"rate": rate, "taxable": taxable}], home)[0][0]
            for name, x, share in ((("CGST", g["cgst"], rate / 2), (second, g["sgst"], rate / 2)) if home else (("IGST", g["igst"], rate),)):
                line(5.6, f"{name} {invoice.percent(share)} on {m(taxable)}:   {m(x)}", align="R")
    line(9, f"Total:   {m(d['total'])}", 14, "B", BLUE, "R")
    line(5, invoice.words(d["total"]), 9, "", GREY, "R")
    p.ln(4)
    if C.get("bank"):
        line(5, clean(C["bank"]), 9, "", GREY)
    p.ln(14)
    line(5, f"For {C['shop']}", 9, "", INK, "R")
    p.ln(9)
    line(5, "Signature", 9, "", GREY, "R")
    return bytes(p.output())


def receipt(d, pay):
    """The paper that says: this money has arrived."""
    m, p, C = invoice.money, page(pay["number"]), d["seller"]
    line = liner(p)
    until = [x for x in d["payments"] if x["id"] <= pay["id"] and not x["reason"]]
    rest = d["total"] - sum(x["amount"] for x in until)
    line(9, "RECEIPT", 17, "B", BLUE, "R")
    p.set_y(14)
    line(8, C["shop"], 15, "B", BLUE)
    line(5, C.get("address", ""), 9, "", GREY)
    p.ln(6)
    if pay["reason"]:
        line(8, f"CANCELLED: {clean(pay['reason'])}", 12, "B", RED)
    line(6.5, f"Number: {pay['number']}\nDate: {invoice.day(pay['day'])}\nReceived from: {clean(d['buyer'])}\nFor invoice: {d['number']} over {m(d['total'])}\nPaid by: {pay['how']}" + (f", reference {clean(pay['ref'])}" if pay["ref"] else ""), 10.5)
    p.ln(4)
    line(11, m(pay["amount"]), 22, "B", BLUE)
    line(6, invoice.words(pay["amount"]), 10, "", GREY)
    p.ln(3)
    line(7, "Paid in full. Thank you." if not rest else f"Still open: {m(rest)}", 12, "B")
    return bytes(p.output())
