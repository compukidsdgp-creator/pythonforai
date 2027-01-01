import hands
from brain import think, report
from proof import check

def my_notes(word):
    """Look into my own notes. Use this first."""
    return open("my_notes.txt", encoding="utf-8").read()


hands.add(my_notes)
question = "Octopuses are colour-blind. How do they match the colours around them?"
talk = [question]

for turn in range(15):
    step = think(talk, hands.TOOLS)
    print(step)
    result = hands.use(step)
    talk += [step, result]
    if result == "finished":
        break

text = report(question, hands.notes)
for ok, sentence in check(text, hands.notes):
    print("OK" if ok else "NO PROOF", sentence)
hands.show(input("Open proof number: "))
