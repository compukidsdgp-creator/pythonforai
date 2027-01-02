# One letter is one picture, 5 pictures are one second. P = a person, . = nobody
pictures = "....P....." + "P" * 40 + "." * 30 + "P" * 25
WAIT = 10       # try 0: the first photo comes too early
PAUSE = 20      # seconds. Try 0: the flood of messages

seen, last, sent = 0, -99, 0
for n, letter in enumerate(pictures):
    now = n / 5
    seen = seen + 1 if letter == "P" else 0
    if seen > WAIT and now - last > PAUSE:
        sent += 1
        last = now
        print(f"{now:5.1f} s  photo sent, seen in {seen} pictures in a row")
print("Messages:", sent)
