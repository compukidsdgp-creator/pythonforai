"""Puts ten invented enquiries into enquiries.csv, so that your board is not empty:  python practice.py
The people are invented. Your own lines in the file stay."""
import csv
from pathlib import Path

FILE = Path(__file__).resolve().parent / "enquiries.csv"
PEOPLE = [("Ravi", "Cotton saree ka price kya hai?"), ("Meera", "Need 40 T-shirts with print for our college fest next Friday"), ("Kabir", "Wrong number sorry"), ("Nisha", "Is this dress available in XL?"),
          ("Farhan", "Mujhe sales ka job chahiye, 2 saal experience"), ("Tara", "Lehenga ki range batao"), ("Imran", "Papa ke liye 2 shirt, size 42. Kal shop aa raha hoon"), ("Leela", "We make websites at low cost. Interested?"),
          ("Joseph", "Kya aap Asansol mein delivery karte ho?"), ("Asha", "3 school uniforms, size 30, before Monday")]


def add(file=FILE):
    file = Path(file)
    old = list(csv.reader(file.open(encoding="utf-8", newline=""))) if file.exists() else []
    new = [list(p) for p in PEOPLE if list(p) not in old]
    with file.open("a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(new)
    return len(new)


if __name__ == "__main__":
    print(add(), "practice enquiries are in enquiries.csv")
