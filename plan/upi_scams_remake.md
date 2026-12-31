# Remake of pfa_upi_scams in the locked standard (design made 31 Dec 2026, 10 PM; nothing built yet)
New idea: "Build a scam detector with me". The student types about 17 lines of Python and gets a window that says in big letters what a QR code will really do. The seven scams stay, but short: they stand around the build, not instead of it. Defence only, invented names, @example ids.

Kit `projects/upi-shield/build_it/` (the old project stays as the full version):
- ready files: `photo.py` (read(name): several sizes and contrast, choose(): file window, closing it ends the program), `sign.py` (big red, yellow or green window with headline and small line), `photos/` (refund, shop_real, shop_swapped, website, autopay from make_samples.py), `check_me.py` (runs the student's file with pretend photos, 7 checks), `start_here.bat/.sh`, `READ_ME_FIRST.txt`, `steps/`.
- the student writes `my_shield.py`:
  1 read: photo.read("refund.png"), print(text): inside is only text, upi://pay?pa=...
  2 take apart: urlsplit, parse_qs: pa = who gets the money, am = how much, tn = the message that lies
  3 warn: sign.show("red", "You will PAY Rs 4999", to)
  4 shop check with the NAME: the changed sticker also gets green. Real failure: anybody can write any name
  5 repair: compare the UPI ID, MY_ID = "asha.tea@example"
  6 any photo: while True + photo.choose(); not a payment code = yellow
  challenge: autopay (upi://mandate) must be red: "It can take money later"
- true moment: the same shop sign, two stickers, both say "Asha Tea Stall", one goes to a stranger.
- hook: "Scan to receive your refund" and the window turns red: "You will PAY Rs 4999".
- must stay from the old video: receiving money needs no PIN and no scan; 1930 and cybercrime.gov.in at the end; look into your own bank app, not at a screenshot. Check the numbers and rules again on official pages before the script is written.
- film: Windows (`film-windows.yml`, pattern `studio/record/film_jarvis.py`), VS Code, no microphone. Different look from Jarvis and phone app: the photo of the code large on the left, the sign as a traffic light.
