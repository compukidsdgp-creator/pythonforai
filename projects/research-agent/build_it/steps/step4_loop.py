import hands
from brain import think

question = "Octopuses are colour-blind. How do they match the colours around them?"
talk = [question]

for turn in range(4):
    step = think(talk, hands.TOOLS)
    print(step)
    result = hands.use(step)
    print(result)
