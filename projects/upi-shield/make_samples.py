"""Makes the practice codes and the practice statement. All names and IDs are invented, and @example is not a real UPI handle."""
from pathlib import Path

import cv2

HERE = Path(__file__).parent / "samples"
CODES = {
    "refund": "upi://pay?pa=refund.desk@example&pn=Refund%20Department&am=4999&cu=INR&tn=Scan%20to%20receive%20your%20refund",
    "shop_real": "upi://pay?pa=asha.tea@example&pn=Asha%20Tea%20Stall&cu=INR",
    "shop_swapped": "upi://pay?pa=quick.cash77@example&pn=Asha%20Tea%20Stall&cu=INR",
    "autopay": "upi://mandate?pa=offers@example&pn=Lucky%20Offer&am=999&cu=INR",
    "app_file": "https://example.com/challan.apk",
}
STATEMENT = """Date,Details,Debit,Credit
2027-02-05,UPI/IN/636512340011/RAVI K,,120
2027-02-05,UPI/IN/636512340078/MEENA S,,"2,500.00"
2027-02-06,UPI/OUT/636612340102/MILK SHOP,64,
2027-02-06,UPI/IN/636612340155/IMRAN A,,50
"""


def main():
    HERE.mkdir(exist_ok=True)
    maker = cv2.QRCodeEncoder.create()
    for name, text in CODES.items():
        code = cv2.copyMakeBorder(maker.encode(text), 3, 3, 3, 3, cv2.BORDER_CONSTANT, value=255)
        cv2.imwrite(str(HERE / f"{name}.png"), cv2.resize(code, None, fx=10, fy=10, interpolation=cv2.INTER_NEAREST))
    (HERE / "statement.csv").write_text(STATEMENT, encoding="utf-8")
    print(len(CODES), "codes and 1 statement in", HERE)


if __name__ == "__main__":
    main()
