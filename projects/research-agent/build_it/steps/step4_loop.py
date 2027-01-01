import hands
from brain import think

question = "Why do we yawn?"
talk = [question]

for turn in range(4):
    step = think(talk, hands.TOOLS)
    print(step)
    result = hands.use(step)
    print(result)
