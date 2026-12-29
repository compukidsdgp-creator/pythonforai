"""How often does the shortcut (who owes most pays who gets most) need more payments than necessary?  python how_often.py
Random trips: 7 expenses, round amounts from 50 to 1500, 2 to all friends share each one."""
import random

from faceoff import fewest


def shortcut(balances):
    owe, get, n = sorted((-v for v in balances.values() if v < 0), reverse=True), sorted((v for v in balances.values() if v > 0), reverse=True), 0
    while owe and get:
        x, n = min(owe[0], get[0]), n + 1
        owe[0] -= x
        get[0] -= x
        owe, get = owe if owe[0] else owe[1:], get if get[0] else get[1:]
    return n


def trip(friends, r):
    b = dict.fromkeys(range(friends), 0)
    for _ in range(7):
        amount, who = r.randrange(50, 1501, 50) * 100, r.sample(range(friends), r.randint(2, friends))
        b[r.randrange(friends)] += amount
        for i, x in enumerate(who):
            b[x] -= amount // len(who) + (i < amount % len(who))
    return b


if __name__ == "__main__":
    for friends in (4, 6, 8):
        r, more = random.Random(7), 0
        for _ in range(2000):
            b = trip(friends, r)
            more += shortcut(b) > fewest(b)
        print(f"{friends} friends: {more} of 2000 trips")
