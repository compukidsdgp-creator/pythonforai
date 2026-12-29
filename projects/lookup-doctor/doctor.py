"""Lookup Doctor: finds risky VLOOKUPs in an Excel file and writes safer formulas for them.

    python doctor.py my-file.xlsx

It only reads the file. It never changes it."""
import re
import sys
import zipfile
from dataclasses import dataclass, field

from openpyxl import load_workbook
from openpyxl.utils import column_index_from_string, get_column_letter
from openpyxl.utils.exceptions import InvalidFileException

RANGE = re.compile(r"^(?P<sheet>(?:'(?:[^']|'')+'|[^'!\s:]+)!)?(?P<a>\$?[A-Z]{1,3})(?P<r1>\$?\d+)?:(?P<b>\$?[A-Z]{1,3})(?P<r2>\$?\d+)?$", re.I)


@dataclass
class Finding:
    where: str
    formula: str
    problems: list = field(default_factory=list)
    index_match: str = ""
    xlookup: str = ""
    note: str = ""


def calls(formula, name="VLOOKUP"):
    """Every VLOOKUP(...) in a formula, also inside other functions, as (text, [arguments])."""
    out, i, quote = [], 0, ""
    while i < len(formula):
        ch = formula[i]
        if quote:
            quote = "" if ch == quote else quote
        elif ch in "\"'":
            quote = ch
        elif formula[i:i + len(name) + 1].upper() == name + "(" and not re.match(r"[\w.]", formula[i - 1:i] or " "):
            args, end = split_args(formula, i + len(name) + 1)
            if end:
                out.append((formula[i:end], args))
        i += 1
    return out


def split_args(text, start):
    """The arguments from just after the opening bracket, and where the closing bracket ends."""
    args, depth, quote, last = [], 0, "", start
    for i in range(start, len(text)):
        ch = text[i]
        if quote:
            quote = "" if ch == quote else quote
        elif ch in "\"'":
            quote = ch
        elif ch in "({":
            depth += 1
        elif ch in ")}" and depth:
            depth -= 1
        elif ch == ")":
            return args + [text[last:i].strip()], i + 1
        elif ch == "," and not depth:
            args.append(text[last:i].strip())
            last = i + 1
    return args, 0


def check(where, call, args):
    """What can go wrong with one VLOOKUP, and the same lookup in two safer ways."""
    f = Finding(where, call)
    if len(args) not in (3, 4):
        return None
    value, table, number = args[:3]
    last = args[3].upper() if len(args) == 4 else None
    # VLOOKUP(a,b,3,) with an empty last part means FALSE. With no last part at all it means TRUE.
    near = last is None or last in ("TRUE", "TRUE()", "1")
    if near:
        f.problems.append("The 4th part is missing, so Excel may give a price that is only near." if last is None
                          else "The 4th part is TRUE: fine for slabs in order, wrong for codes and names.")
    fixed = number.isdigit()
    if fixed and int(number) > 1:
        f.problems.append(f"It counts {number} columns. One new column inside the table, and it reads the wrong one.")
    m = RANGE.match(table)
    if not m or not fixed:
        f.note = "" if not fixed else "This table has a name, so write the two columns yourself."
        return f if f.problems else None
    a, b = (column_index_from_string(m[k].replace("$", "")) for k in "ab")
    if not 1 <= int(number) <= b - a + 1:
        f.problems = [f"The table has {b - a + 1} columns, but the formula asks for number {number}. Excel shows an error."]
        return f

    def column(i):
        name = "$" + get_column_letter(i)
        return f"{m['sheet'] or ''}{name}{m['r1'] or ''}:{name}{m['r2'] or ''}"

    look, give = column(a), column(a + int(number) - 1)
    f.index_match = f"=INDEX({give},MATCH({value},{look},0))"
    f.xlookup = f'=XLOOKUP({value},{look},{give},"Not found")'
    if near:
        f.note = "For slabs in order (discount, grade, tax), keep TRUE. These two formulas look for the exact value."
    return f if f.problems else None


def examine(path):
    book = load_workbook(path)
    found, total, new = [], 0, 0
    for sheet in book.worksheets:
        for row in sheet.iter_rows():
            for cell in row:
                text = cell.value if isinstance(cell.value, str) else getattr(cell.value, "text", None)
                if not isinstance(text, str) or not text.startswith("="):
                    continue
                new += len(calls(text, "XLOOKUP")) + len(calls(text, "_XLFN.XLOOKUP"))
                for call, args in calls(text):
                    total += 1
                    f = check(f"{sheet.title}!{cell.coordinate}", call, args)
                    if f:
                        found.append(f)
    return found, total, new


def report(found, total, new):
    out = [f"VLOOKUPs in this file: {total}. At risk: {len(found)}."]
    for f in found:
        out += ["", f"{f.where}   {f.formula}"] + [f"  ! {p}" for p in f.problems]
        if f.index_match:
            out += [f"  INDEX-MATCH  {f.index_match}", f"  XLOOKUP      {f.xlookup}"]
        if f.note:
            out.append(f"  Note: {f.note}")
    if new:
        out += ["", f"XLOOKUPs in this file: {new}. They do not work in Excel 2016 and 2019."]
    return "\n".join(out)


def main(argv):
    if len(argv) != 1:
        print("Use it like this: python doctor.py my-file.xlsx")
        return 2
    try:
        print(report(*examine(argv[0])))
    except FileNotFoundError:
        print(f"I cannot find {argv[0]}. Is it in this folder?")
        return 1
    except (InvalidFileException, zipfile.BadZipFile, KeyError):
        print("I can read .xlsx and .xlsm files. Open yours in Excel and use Save As, .xlsx. A file with a password does not open here.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
