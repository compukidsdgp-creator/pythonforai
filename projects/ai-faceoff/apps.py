"""How to use each of the three apps, like a person with a thumb. The apps themselves are never changed."""
import re

FILES = {"ChatGPT": "answers/chatgpt.html", "Gemini": "answers/gemini.html", "Claude": "answers/claude.html"}


def paise(text):
    """'₹1,064.50' -> 106450. Reads what a person reads on the screen."""
    m = re.search(r"(\d[\d,]*)(?:\.(\d{1,2}))?", text)
    if not m:
        raise ValueError(f"no number in {text!r}")
    return int(m[1].replace(",", "")) * 100 + int((m[2] or "").ljust(2, "0"))


class App:
    S = {}                                                     # selectors, one set for each app

    def __init__(self, page):
        self.p, self.asked = page, []
        page.on("dialog", lambda d: (self.asked.append(d.message), d.accept()))

    def all(self, key):
        return self.p.locator(self.S[key])

    def one(self, key, name):
        """The row of the list that belongs to this name."""
        rows = self.all(key)
        for i in range(rows.count()):
            if self.title(key, rows.nth(i)) == name:
                return rows.nth(i)

    def title(self, key, row):
        return row.locator(self.S[key + "_name"]).first.inner_text().strip() if self.S.get(key + "_name") else re.sub(r"[✕×]|Remove", "", row.inner_text()).strip()

    def add_friend(self, name):
        self.all("friend_input").fill(name)
        self.all("friend_add").tap()

    def remove_friend(self, name):
        self.one("friend", name).locator("button").tap()

    def friends(self):
        rows = self.all("friend")
        return [self.title("friend", rows.nth(i)) for i in range(rows.count())]

    def choices(self):
        """Everybody who can be chosen in the form, as payer or as sharer."""
        return set(self.all("payer").locator("option").all_inner_texts()) | set(x.strip() for x in self.all("share").all_inner_texts())

    def fill(self, what, amount, payer, sharers):
        self.all("what").fill(what)
        self.all("amount").fill(amount)
        o = self.all("payer").locator("option")
        self.all("payer").select_option(value=next(o.nth(i).get_attribute("value") for i in range(o.count()) if o.nth(i).inner_text().strip() == payer))
        rows = self.all("share")
        for i in range(rows.count()):
            if rows.nth(i).locator("input").is_checked() != (rows.nth(i).inner_text().strip() in sharers):
                rows.nth(i).tap()

    def add(self, what, amount, payer, sharers):
        self.fill(what, str(amount), payer, sharers)
        self.all("save").tap()

    def edit(self, what, *new):
        self.one("expense", what).get_by_role("button", name="Edit").tap()
        if new:
            self.fill(*new)
            self.all("save").tap()

    def delete(self, what):
        self.one("expense", what).get_by_role("button", name=re.compile("^Del")).tap()

    def total(self):
        return paise(self.all("total").inner_text())

    def balances(self):
        rows, out = self.all("balance"), {}
        for i in range(rows.count()):
            t = rows.nth(i).locator(self.S["balance_money"]).first.inner_text()
            out[self.title("balance", rows.nth(i))] = 0 if not re.search(r"\d", t) else paise(t) * (-1 if re.search(r"owes|^\s*-", t, re.I) else 1)
        return out

    def payments(self):
        rows, out = self.all("payment"), []
        for i in range(rows.count()):
            m = re.match(r"\s*(\w+)\s+pays\s+(\w+)\s*(.*)", rows.nth(i).inner_text(), re.S)
            if m:
                out.append((m[1], m[2], paise(m[3])))
        return out

    def expenses(self):
        """What the list shows, line by line, so two moments can be compared."""
        rows = self.all("expense")
        return [re.sub(r"\s+", " ", rows.nth(i).inner_text()) for i in range(rows.count())] if self.p.locator(self.S["expense"]).get_by_role("button").count() else []

    def state(self):
        return {"friends": self.friends(), "total": self.total(), "balances": self.balances(), "payments": self.payments(), "expenses": self.expenses()}


class ChatGPT(App):
    S = dict(friend_input="#friendName", friend_add="button:has-text('Add Friend')", friend="#friendList .friend", what="#description", amount="#amount", payer="#payer", share="#participants label",
             save="#saveExpense", total="#total", balance="#balances .balance-row", balance_name="strong", balance_money="span", payment="#settlements .settlement", expense="#expenseList .expense-item", expense_name=".expense-title")


class Gemini(App):
    S = dict(friend_input="#friendNameInput", friend_add="#addFriendBtn", friend="#friendsList .chip", what="#expDesc", amount="#expAmount", payer="#expPayer", share="#expShares label",
             save="#saveExpenseBtn", total="#totalAmount", balance="#balancesList .item", balance_name=".item-title", balance_money=".badge", payment="#settlementsList .settle-item", expense="#expensesList .item", expense_name=".item-title")

    def title(self, key, row):                                 # this app writes "Hotel · ₹1200.00" in one line
        return super().title(key, row).split(" · ")[0]


class Claude(App):
    S = dict(friend_input="#friendName", friend_add="#friendForm button", friend="#friendList li", friend_name="span", what="#what", amount="#amount", payer="#payer", share="#shareList label",
             save="#saveButton", total="#total", balance="#balanceList li:has(.line)", balance_name=".line span", balance_money=".money", payment="#paymentList li", expense="#expenseList li:has(button)", expense_name=".line span")


ALL = {"ChatGPT": ChatGPT, "Gemini": Gemini, "Claude": Claude}
