import hands
from brain import think

question = "Why do we yawn?"
talk = [question]

for turn in range(15):
    step = think(talk, hands.TOOLS)
    print(step)
    result = hands.use(step)
    talk += [step, result]
    if result == "finished":
        break
