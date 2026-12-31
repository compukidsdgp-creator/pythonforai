# UPI Shield: check before you pay

A small Python tool for families and shopkeepers in India. It does three things:

1. **Check a QR code.** It reads the code and says what will happen, for example: *You will PAY Rs 4,999. You will not receive anything.*
2. **Is it my own QR?** A shopkeeper checks that nobody has pasted another code over the one on the counter.
3. **Did the money come?** It looks for the 12-digit UPI reference number in your bank statement, not at a screenshot.

It runs on your own laptop. No picture, statement or number is sent anywhere. Free, no API key.

## Build it yourself first
The folder `build_it` is the lesson of the video: you start with an empty file and write 17 lines. Begin with `build_it/READ_ME_FIRST.txt`. In a terminal in the folder `build_it`:
```
.\start_here.bat
python my_shield.py
python check_me.py
```
Mac and Linux: `sh start_here.sh`. The files of all steps are in `build_it/steps`.

## The full version
```
pip install -r requirements.txt
python make_samples.py
python qr_check.py samples/refund.png
streamlit run app.py
```
All names and UPI IDs in `samples/` are invented. `@example` is not a real UPI handle, so nobody can pay these codes.

Your bank's CSV needs the columns `Date`, `Details` and `Credit`. Rename them if your bank uses other names.

## What it cannot do
- It cannot tell you if a person is honest. It only tells you what a code does and if money came.
- It shows the name written inside the code, but **anyone can write any name there**. Trust the bank name that your payment app shows before the PIN.
- A statement can be some minutes or hours old. For a payment right now, open your bank app.

## The one rule
To **receive** money from somebody you never scan a QR code and never enter a PIN. (The one place where you scan and get something back is a UPI cash point, where you hand over or take cash.) Source: RBI, [BE(A)WARE booklet](https://www.rbi.org.in/commonperson/Upload/english/Content/PDFs/English%20BEAWARE.pdf).

## Lost money?
Call **1930** at once, tell your bank, and report on [cybercrime.gov.in](https://cybercrime.gov.in). Keep the reference number, time and screenshots.

## Tests
`pytest -q` runs 29 tests, among them 216 computer-made pictures of codes that are turned, tilted, dark or blurred.

**Never put a real statement or a photo of a real QR code on GitHub.** The `.gitignore` skips files that start with `my_`.

Licence: MIT
