"""Recalculate a workbook with LibreOffice (headless) and return a values-only copy — used by the tests."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def recalc(xlsx):
    tmp = Path(tempfile.mkdtemp())
    src = tmp / "in.xlsx"
    shutil.copy(xlsx, src)
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    subprocess.run([soffice, "--headless", "--calc", "--convert-to", "xlsx", "--outdir", str(tmp / "out"), str(src)],
                   check=True, capture_output=True, timeout=180)
    return tmp / "out" / "in.xlsx"


if __name__ == "__main__":
    print(recalc(sys.argv[1]))
