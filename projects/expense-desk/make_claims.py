"""Writes the practice sheet claims.xlsx: 80 expense claims of an invented office, as untidy as real ones."""
import random
from datetime import date, timedelta

from openpyxl import Workbook
from openpyxl.styles import Font

NOTES = {
    "Travel": """ola to client office|auto station se office|metro card recharge|petrol, site visit|bus ticket Asansol|parking at mall meeting
cab airport drop late night|train ticket Kolkata tatkal|toll, highway trip|rickshaw bank gaya tha|bike petrol 2 din|uber wapas ghar, late shift
hotel 1 night Ranchi visit|flight change fee|taxi for 3 people, client pickup|e-rickshaw to courier office""",
    "Food": """chai samosa, team meeting|lunch with client|biscuit and coffee for guests|dinner late work 4 log|water jar 20 L|birthday cake Meera
nashta, Sunday work|sweets for Diwali, office|juice for visitors|thali, site visit day|coffee powder pantry|pizza, project night
milk packet weekly|snacks for interview day""",
    "Stationery": """A4 paper 2 rim|printer ink black|pen box 1|sticky notes and marker|files and folders, audit|whiteboard duster
visiting cards 200 pcs|stapler pins|register 3 nos|calculator for accounts|envelope brown 50|xerox of tender papers
cutter blade, tape for desk""",
    "Phone and internet": """mobile recharge Kabir|office wifi bill Oct|sim card new number|broadband Nov|data pack, field work|wifi router rent
landline bill|recharge office phone 84 din|wifi bill Dec|internet dongle recharge""",
    "Repairs": """AC service|printer not working, mechanic|chair wheel change|plumber washroom tap|laptop screen repair|door lock new
fan capacitor|electrician, 2 switch board|inverter battery water|CCTV cable fixing|keyboard replaced|carpenter drawer theek kiya
paint work small wall""",
    "Courier": """documents to Delhi, speed post|courier to client Pune|parcel return charge|DTDC sample box|speed post tender|porter tempo, 5 cartons
registered post 2 letters|courier passport copy|packing + parcel to Surat|bike delivery of cheque|courier samples Siliguri|post office stamps
invoice originals by courier|parcel pickup fee""",
}
PRICE = {"Travel": (60, 4200), "Food": (80, 2600), "Stationery": (40, 1900), "Phone and internet": (199, 1500), "Repairs": (150, 5200), "Courier": (45, 1400)}
NAMES = ["Asha", "Ravi", "Meera", "Kabir", "Nisha"]


def claims():
    """[(date, name, note, amount, right head)], always the same 80 rows."""
    r = random.Random(2026)
    rows = [(n.strip(), head) for head, text in NOTES.items() for n in text.replace("\n", "|").split("|")]
    r.shuffle(rows)
    start, out = date(2026, 10, 1), []
    for i, (note, head) in enumerate(rows):
        low, high = PRICE[head]
        out.append((start + timedelta(days=int(i * 91 / len(rows))), r.choice(NAMES), note, int(low * (high / low) ** r.random()), head))
    return out


def untidy(i, day, amount):
    """The same date and amount, typed the way five people type them."""
    dates = [day.strftime("%d/%m/%Y"), day.strftime("%d-%m-%y"), day.strftime("%d %b %Y"), day.strftime("%d.%m.%Y"), day]
    money = [amount, f"₹{amount:,}", f"{amount}/-", f"Rs {amount}", f"Rs. {amount:,}/-"]
    return dates[i * 7 % 5], money[(i * 3 + i // 5) % 5]


def main(path="claims.xlsx"):
    wb = Workbook()
    ws = wb.active
    ws.title = "Claims"
    ws.append(["Date", "Name", "Note", "Amount"])
    for i, (day, name, note, amount, _) in enumerate(claims()):
        d, a = untidy(i, day, amount)
        ws.append([d, name, note, a])
    for c in ws[1]:
        c.font = Font(bold=True)
    for col, w in zip("ABCD", (14, 10, 36, 14)):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2, max_col=1):
        row[0].number_format = "dd/mm/yyyy"
    wb.save(path)


if __name__ == "__main__":
    main()
