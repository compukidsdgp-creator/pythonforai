"""One weak spot of each app that the twelve tests do not look for:  python weak_spots.py
Found by an independent check after the tests. They do not change the score, because the test list was fixed before."""
from playwright.sync_api import sync_playwright

import faceoff as f


def chatgpt(a):
    """You are editing an expense and add a friend: payer and sharers jump back to the first friend and to everybody."""
    f.start(a, ["Asha", "Kabir", "Meera"], [("Taxi", 500, "Meera", "Kabir Meera")])
    a.edit("Taxi")
    a.add_friend("Ravi")
    a.all("save").tap()
    return a.balances(), a.balances() != dict(Asha=0, Kabir=-25000, Meera=25000, Ravi=0)


def claude(a):
    """More than 20 people with open balances: it uses the same shortcut as the others. 21 people in 7 groups of 3 need 14 payments."""
    names = [f"P{i}" for i in range(21)]
    f.start(a, names)
    for k in range(7):
        x, y, z = names[3 * k:3 * k + 3]
        a.add(f"a{k}", 100 + 10 * k, x, [z])
        a.add(f"b{k}", 203 + 14 * k, y, [z])
    return len(a.payments()), len(a.payments()) > 14


def gemini(a):
    """A new trip: nobody is ticked as a sharer, although "Add Expense" later starts with everybody ticked. So the first expense needs a tap for each friend."""
    f.start(a, ["Asha", "Kabir", "Meera"])
    rows = a.all("share")
    ticked = [rows.nth(i).inner_text().strip() for i in range(rows.count()) if rows.nth(i).locator("input").is_checked()]
    return ticked, ticked == []


def run():
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        return {n: t(f.open_app(b, n)) for n, t in (("ChatGPT", chatgpt), ("Claude", claude), ("Gemini", gemini))}


if __name__ == "__main__":
    for n, (what, weak) in run().items():
        print(n, what, "weak spot confirmed" if weak else "not found")
