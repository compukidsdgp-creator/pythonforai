"""Makes three harmless files of our own in the folder "practice":  python practice_files.py
Your own files are not touched. Delete the folder when you do not need it any more."""
import math
import struct
import wave
from pathlib import Path

FOLDER = Path(__file__).resolve().parent / "practice"
DOCS = {"Resume.pdf": "Resume (practice file)", "Bijli_Bill_January.pdf": "Electricity bill, January (practice file)"}
TUNES = {"Barish.wav": (0, 3, 7, 10, 7, 3, 5, 8, 12, 8, 5, 3)}


def pdf(text):
    body = f"BT /F1 28 Tf 60 740 Td ({text}) Tj ET".encode()
    parts = [b"<</Type/Catalog/Pages 2 0 R>>", b"<</Type/Pages/Kids[3 0 R]/Count 1>>", b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 595 842]/Resources<</Font<</F1 5 0 R>>>>/Contents 4 0 R>>",
             b"<</Length %d>>stream\n%s\nendstream" % (len(body), body), b"<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>"]
    out, at = b"%PDF-1.4\n", []
    for i, p in enumerate(parts, 1):
        at.append(len(out))
        out += b"%d 0 obj" % i + p + b"endobj\n"
    table = b"xref\n0 6\n0000000000 65535 f \n" + b"".join(b"%010d 00000 n \n" % a for a in at)
    return out + table + b"trailer<</Size 6/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF" % len(out)


def tune(path, notes, rate=22050):
    data = bytearray()
    for n in notes * 2:
        f = 261.6 * 2 ** (n / 12)
        for i in range(int(rate * .42)):
            t = i / rate
            data += struct.pack("<h", int(9000 * math.exp(-4 * t) * (math.sin(2 * math.pi * f * t) + .4 * math.sin(4 * math.pi * f * t))))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(rate)
        w.writeframes(bytes(data))


def make(folder=FOLDER):
    folder.mkdir(exist_ok=True)
    for name, text in DOCS.items():
        (folder / name).write_bytes(pdf(text))
    for name, notes in TUNES.items():
        tune(folder / name, notes)
    return [*DOCS, *TUNES]


if __name__ == "__main__":
    print("In the folder practice:", ", ".join(make()))
