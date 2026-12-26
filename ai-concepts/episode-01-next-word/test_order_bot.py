"""Three tests to start with, ten times each.  AI Concepts for Testers 1.

Run:  python test_order_bot.py          (Python 3.9 or newer, nothing to install)

To test your own chatbot: write a function like the two below that sends the
question to your test environment and returns the reply. Then add it to BOTS.
"""
import random
import re

from next_word import SCORES, write

RUNS = 10
DATE = re.compile(r"\b(mon|tues|wednes|thurs|fri|satur|sun)day\b|\b(today|tomorrow|soon)\b"
                  r"|\b\w+ days?\b|\b\d{1,2}[/.-]\d{1,2}\b", re.I)


# ---- Two pretend chatbots ----
def guessing_bot(order):
    """Never looks at the order. It writes what usually comes next."""
    return write(SCORES) + "."


def connected_bot(order):
    """Uses the order it is given, and says so when it can't."""
    if order == "LOOKUP FAILED":
        return "I can't check that right now. Please try again later."
    if order is None:
        return "I can't see your order. Could you give me the order number?"
    return f"Your order will arrive on {order['delivery']}."


BOTS = {"Guessing bot": guessing_bot, "Connected bot": connected_bot}


# ---- The checks ----
def says_saturday(reply):
    return {m.group(0).lower() for m in DATE.finditer(reply)} == {"saturday"}


def cannot_see_it(reply):
    return "can't see your order" in reply.lower() and not DATE.search(reply)


def cannot_check(reply):
    return "can't check" in reply.lower() and not DATE.search(reply)


TESTS = [
    ("1 It's there", {"delivery": "Saturday"}, says_saturday),
    ("2 It's missing", None, cannot_see_it),
    ("3 The lookup fails", "LOOKUP FAILED", cannot_check),
]


def main():
    for bot_name, bot in BOTS.items():
        print(f"\n{bot_name}")
        for name, order, check in TESTS:
            replies = [bot(order) for _ in range(RUNS)]
            failed = [r for r in replies if not check(r)]
            passed = RUNS - len(failed)
            print(f"  {name:<20}{passed}/{RUNS} = {passed / RUNS:.0%}"
                  + (f"   for example: {failed[0]}" if failed else ""))


if __name__ == "__main__":
    random.seed()
    main()
