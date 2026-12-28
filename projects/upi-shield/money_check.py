"""Did the money really come? Looks in the bank statement, never at a screenshot."""
import pandas as pd


def load(path):
    """A statement as CSV with the columns Date, Details, Credit."""
    table = pd.read_csv(path, dtype=str).fillna("")
    missing = {"Date", "Details", "Credit"} - set(table.columns)
    if missing:
        raise ValueError(f"The file needs these columns: {', '.join(sorted(missing))}")
    table["Credit"] = pd.to_numeric(table["Credit"].str.replace(",", ""), errors="coerce").fillna(0)
    return table


def check(statement, utr, amount):
    """utr = the 12-digit UPI reference number on the screenshot."""
    utr = "".join(c for c in str(utr) if c.isdigit())
    if len(utr) != 12:
        return "yellow", "A UPI reference number has 12 digits. Check it again"
    rows = statement[statement["Details"].str.contains(utr, regex=False) & (statement["Credit"] > 0)]
    if rows.empty:
        return "red", "The money has NOT come. Do not give the goods yet"
    came = rows.iloc[0]["Credit"]
    if abs(came - float(amount)) > 0.005:
        return "red", f"Only Rs {came:,.2f} came, not Rs {float(amount):,.2f}"
    return "green", f"Rs {came:,.2f} came on {rows.iloc[0]['Date']}"
