# The red pen of the agent. No AI here, only Python.
quotes = ["Skin cells called iridophores reflect light from the environment.",
          "There is evidence that skin cells can detect light without the eyes."]
report = ["Some skin cells reflect light from the environment [1]",
          "The skin can detect light without the eyes [2]",
          "Octopuses hide perfectly even in the dark [1]"]

def words(text):
    return {w.strip(".,").lower()[:5] for w in text.split() if len(w) > 3}

for line in report:
    sentence, number = line[:-1].split(" [")
    quote = quotes[int(number) - 1]
    have = words(sentence)
    found = have & words(quote)
    share = len(found) / len(have)
    print("OK  " if share >= 0.5 else "OUT ", f"{share:.0%}", sentence)
