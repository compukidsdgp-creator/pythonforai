import hands
from brain import think

question = "Why do we yawn?"
talk = [question]

step = think(talk, hands.TOOLS)
print(step)
result = hands.use(step)
print(result)
