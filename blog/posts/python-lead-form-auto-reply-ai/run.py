# The idea without any AI: save, reply, then sort. Try your own enquiries.
enquiries = [
    ("Asha", "5 cotton kurta chahiye, 20 February ko shaadi hai"),
    ("Asha", "5 cotton kurta chahiye, 20 February ko shaadi hai"),   # she clicked twice
    ("Kabir", "cotton saree ka price kya hai?"),
    ("Joseph", "Mujhe job chahiye"),
]

def sort(message):                      # in the project, an AI model does this
    m = message.lower()
    if "job" in m:
        return "cold"
    return "hot" if any(c.isdigit() for c in m) else "warm"

saved, days = {}, {"hot": 0, "warm": 2, "cold": 7}
for name, message in enquiries:
    key = (name, message)               # same person, same words
    if key in saved:
        print("Double click, no second mail to", name)
        continue
    saved[key] = "new"                                   # 1 save
    print(f"To {name}: Namaste {name}, we have your enquiry.")   # 2 reply

for key in saved:                                        # 3 sort, nobody waits now
    saved[key] = sort(key[1])

print()                                                  # 4 remind
for (name, message), heat in sorted(saved.items(), key=lambda x: days[x[1]]):
    print(f"{heat:5} contact in {days[heat]} days: {name}")
