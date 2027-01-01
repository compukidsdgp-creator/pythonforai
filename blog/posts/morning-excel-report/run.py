# One date, two ways to read it. Change the list, then run it again.
from datetime import datetime

dates = ["10/02/2027", "11/02/2027", "12/02/2027", "13/02/2027"]

def guess(text):                        # month first, as pandas guessed in the video
    return datetime.strptime(text, "%m/%d/%Y")

def told(text):                         # we write the format: day, month, year
    return datetime.strptime(text, "%d/%m/%Y")

for text in dates:
    try:
        wrong = f"{guess(text):%d %B}"
    except ValueError:
        wrong = "STOP: there is no month 13"
    print(f"{text}   guessed: {wrong:<28} told: {told(text):%d %B}")

print()
print("No error for twelve days. That is why you write the format yourself.")
