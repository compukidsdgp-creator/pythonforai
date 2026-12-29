"""Try the bot without Meta, without a number and without cost:  python practice.py
You are the customer. Your words go through the same code as a real message. Nothing leaves this computer. It uses its own file, practice.db."""
import time
from datetime import datetime

import bot
import shop


def outbox(to, words):
    print("\n".join("  bot> " + x for x in words.split("\n") if x))
    return f"practice-{time.time_ns()}"


if __name__ == "__main__":
    bot.answers()                                              # a mistake in answers.md is told now
    con, me = bot.connect(shop.FILE.with_name("practice.db")), f"practice-{time.time_ns()}"
    print("Write as a customer. Try: Sunday ko khula hai?   An empty line ends it.")
    while text := input("you> ").strip():
        line = bot.save(con, f"{me}-{time.time_ns()}", me, None, "Practice customer", text, datetime.now())
        what = bot.work(con, line, outbox)
        print(f"  ({what})")
        if what == "person":                                   # in a real chat the bot is quiet from here on
            print("  A person was called. Practice goes on with a new customer.")
            me = f"practice-{time.time_ns()}"
