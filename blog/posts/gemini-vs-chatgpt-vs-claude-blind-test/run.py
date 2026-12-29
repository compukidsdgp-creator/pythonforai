# The puzzle: the usual shortcut against the true minimum.
from itertools import combinations

balance = {"Asha": -400, "Kabir": 250, "Meera": 200, "Ravi": -450, "Tara": -100, "Joy": 500}
print("Sum of all balances:", sum(balance.values()))

def shortcut(b):
    b, n = dict(b), 0
    while any(b.values()):
        debtor, winner = min(b, key=b.get), max(b, key=b.get)
        amount = min(-b[debtor], b[winner])
        b[debtor] += amount
        b[winner] -= amount
        n += 1
        print(f"  {debtor} pays {winner} {amount}")
    return n

def groups(people):
    """The largest number of groups that settle among themselves."""
    if not people:
        return 0
    first, rest = people[0], people[1:]
    best = 0
    for size in range(len(rest) + 1):
        for c in combinations(rest, size):
            if balance[first] + sum(balance[x] for x in c) == 0:
                best = max(best, 1 + groups([x for x in rest if x not in c]))
    return best

print("Shortcut:")
print("  payments:", shortcut(balance))
people = [n for n, v in balance.items() if v]
print("True minimum:", len(people), "people -", groups(people), "groups =", len(people) - groups(people))
