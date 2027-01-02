# One second is two pictures. P = the model found the phone, . = it did not.
pictures = "PPPPPP.PPPPPP..PPPPPPP" + "." * 12 + "PPPP"
PATIENCE = 2                # try 0, then run it again

start, last, told = None, -99, False
for n, seen in enumerate(pictures):
    now = n / 2
    if seen == "P":
        start, last = now if start is None else start, now
    elif now - last > PATIENCE:
        start, told = None, False
    seconds = now - start if start is not None else 0
    print(f"{now:5.1f} s  {seen}  clock: {seconds:.1f}", end="")
    if seconds > 5 and not told:
        print("   -> Put me down!", end="")
        told = True
    print()
