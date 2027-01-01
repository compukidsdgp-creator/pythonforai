# The red pen of the agent. No AI here, only Python.
notes = ["One study states that yawning occurs when one's blood contains more carbon dioxide.",
         "Often, if one person yawns, this may cause another person to yawn."]
report = ["Yawning occurs when the blood contains more carbon dioxide [1]",
          "One person yawns, and this may cause another person to yawn [2]",
          "Students never yawn in class [1]"]

def words(text):
    return {w.strip(".,").lower()[:5] for w in text.split() if len(w) > 3}

for line in report:
    sentence, number = line[:-1].split(" [")
    have = words(sentence)
    found = have & words(notes[int(number) - 1])
    print("OK      " if len(found) >= len(have) / 2 else "NO PROOF", sentence)
# The first sentence is OK, but look: "One study states that" is gone.
