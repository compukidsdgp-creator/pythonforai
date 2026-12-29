"""Opens the practice file in LibreOffice Calc, reads the results, adds one new column, reads them again.
Run with the Python that has LibreOffice's 'uno' module: /usr/bin/python3 tests/calc_run.py file.xlsx out.json"""
import json
import subprocess
import sys
import time
from pathlib import Path

import uno
from com.sun.star.beans import PropertyValue


def connect():
    local = uno.getComponentContext()
    find = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
    for _ in range(60):
        try:
            return find.resolve("uno:socket,host=127.0.0.1,port=2002;urp;StarOffice.ComponentContext")
        except Exception:
            time.sleep(1)
    raise SystemExit("LibreOffice did not start")


def read(doc, name):
    s = doc.Sheets.getByName(name)
    cur = s.createCursor()
    cur.gotoEndOfUsedArea(False)
    a = cur.RangeAddress
    return [[s.getCellByPosition(c, r).String for c in range(a.EndColumn + 1)] for r in range(a.EndRow + 1)]


def main(path, out):
    office = subprocess.Popen(["soffice", "--headless", "--norestore", "--accept=socket,host=127.0.0.1,port=2002;urp;"])
    try:
        ctx = connect()
        desk = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
        hidden = PropertyValue()
        hidden.Name, hidden.Value = "Hidden", True
        doc = desk.loadComponentFromURL(Path(path).resolve().as_uri(), "_blank", 0, (hidden,))
        doc.calculateAll()
        res = {"before": {n: read(doc, n) for n in ("Bill", "Without FALSE", "More")}}
        prices = doc.Sheets.getByName("Prices")
        prices.Columns.insertByIndex(2, 1)                       # a new column C, like Insert in Excel
        prices.getCellByPosition(2, 0).String = "Shelf"
        doc.calculateAll()
        res["after"] = {n: read(doc, n) for n in ("Bill", "Prices")}
        res["formulas_after"] = [doc.Sheets.getByName("Bill").getCellByPosition(c, 1).Formula for c in (2, 3, 4)]
        conf = ctx.ServiceManager.createInstanceWithContext("com.sun.star.configuration.ConfigurationProvider", ctx)
        arg = PropertyValue()
        arg.Name, arg.Value = "nodepath", "/org.openoffice.Setup/Product"
        res["version"] = conf.createInstanceWithArguments("com.sun.star.configuration.ConfigurationAccess", (arg,)).getByName("ooSetupVersionAboutBox")
        Path(out).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        doc.close(True)
    finally:
        try:
            desk.terminate()
        except Exception:
            pass
        office.terminate()


if __name__ == "__main__":
    main(*sys.argv[1:3])
