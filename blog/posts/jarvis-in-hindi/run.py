from datetime import datetime

# The repair of step 4. Change the sentence or the list, then run it again.
heard = "जार्विस टाइम बताओ"

TIME = ["समय", "टाइम"]

print("One word: ", "समय" in heard)
print("The list: ", any(word in heard for word in TIME))

if any(word in heard for word in TIME):
    now = datetime.now()
    answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
else:
    answer = "यह मुझे नहीं आता।"

print("You:   ", heard)
print("Jarvis:", answer)
