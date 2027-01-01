"""Two new days are added to the end of sales.csv, as a shop does it every evening:   python add_sales.py
A second start changes nothing."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = """12/02/2027,Notebook,20,60
12/02/2027,Lunch box,9,320
12/02/2027,Pen set,11,120
13/02/2027,School bag,5,850
13/02/2027,Water bottle,14,240
13/02/2027,Geometry box,16,180
13/02/2027,Notebook,22,60
"""

f = HERE / "sales.csv"
old = f.read_text(encoding="utf-8").rstrip("\n") + "\n"
if NEW in old:
    print("These two days are in the list already.")
else:
    f.write_text(old + NEW, encoding="utf-8")
    print("Added: 12 February, 3 sales. 13 February, 4 sales.")
