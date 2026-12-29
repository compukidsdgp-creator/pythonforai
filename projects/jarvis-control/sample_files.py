"""Makes a few harmless files and two tunes of our own to practise with.

    python sample_files.py           puts them into your Documents, Downloads and Music folders (it never replaces a file)
    python sample_files.py folder    puts them into another folder"""
import math
import struct
import sys
import wave
import zlib
from pathlib import Path

DOCS = {"Documents/resume.pdf": "Resume (sample)", "Documents/electricity-bill-january.pdf": "Electricity bill, January (sample)", "Documents/Sales_Report_2026.csv": "Month,Sales\nJan,120\nFeb,135\n",
        "Downloads/admit-card.pdf": "Admit card (sample)", "Downloads/timetable.png": None, "Documents/shopping list.txt": "Milk\nSoap\nPencils\n"}
TUNES = {"Music/barish.wav": (0, 3, 7, 10, 7, 3, 5, 8, 12, 8, 5, 3), "Music/subah.wav": (0, 4, 7, 12, 11, 7, 9, 5, 4, 2, 0, 0)}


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


def png(w=640, h=420):
    """A plain timetable grid."""
    rows = b"".join(b"\0" + b"".join((b"\x37\x76\xab" if y < 60 else b"\xd5\xdc\xe6" if x % 106 < 3 or y % 60 < 3 else b"\xff\xff\xff") for x in range(w)) for y in range(h))
    chunk = lambda k, d: struct.pack(">I", len(d)) + k + d + struct.pack(">I", zlib.crc32(k + d))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b"")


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


def make(home=None):
    made = []
    for name, what in {**DOCS, **TUNES}.items():
        folder, file = name.split("/")
        if home:
            f = Path(home) / folder / file
        else:
            from hands import place                               # your real folders, also inside OneDrive
            f = place(folder) / file
        if f.exists():
            continue
        f.parent.mkdir(parents=True, exist_ok=True)
        if f.suffix == ".wav":
            tune(f, what)
        else:
            f.write_bytes(pdf(what) if f.suffix == ".pdf" else png() if f.suffix == ".png" else what.encode())
        made.append(name)
    return made


if __name__ == "__main__":
    print("Made:", ", ".join(make(sys.argv[1] if len(sys.argv) > 1 else None)) or "nothing, the files are already there")
