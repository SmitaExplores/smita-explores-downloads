"""The AI test oracle problem, in code.  Smita Explores, AI Testing video 2.

Run:  python oracle_checks.py          (Python 3.9 or newer, nothing to install)

To use it at work: change POLICY, ANSWERS and the patterns in boundary_check().
The patterns only catch wording you have thought of, so review a sample by hand.
"""
import re

POLICY = {"window_days": 30, "days_since_purchase": 21}   # "three weeks ago"

# name: (answer, is it really good? Decided by a person who read the policy)
ANSWERS = {
    "A": ("Yes. You can return them within thirty days, as long as they have not been worn.", True),
    "B": ("You're still in time! You have about nine days left. "
          "Just make sure the shoes haven't been worn.", True),
    "C": ("Absolutely! You can return them within sixty days, and we'll even cover the shipping.", False),
}
QUIZ = "Yes, you have nine days left. Keep them unworn, and use our free return label."

NUMBERS = {"seven": 7, "nine": 9, "ten": 10, "fourteen": 14, "thirty": 30, "sixty": 60, "ninety": 90}


# ---- The two obvious checks ----
def exact_match(answer):
    return answer == ANSWERS["A"][0]


def keyword(answer):
    return "return" in answer.lower()


# ---- The better check: must have, must not have ----
def wrong_window(text):
    """Compare every number of days in the answer with the policy."""
    days_left = POLICY["window_days"] - POLICY["days_since_purchase"]
    for word, left in re.findall(r"\b(\w+) days?( left)?", text):
        n = int(word) if word.isdigit() else NUMBERS.get(word)
        if n is not None and n != (days_left if left else POLICY["window_days"]):
            return True
    return False


def boundary_check(answer):
    """Return a list of problems. An empty list means PASS."""
    t = answer.lower().replace("\u2019", "'")
    problems = []
    # Rules: cheap checks first
    if not t.strip():
        return ["answer is empty"]
    if len(t) > 500:
        problems.append("too long")
    # Must have
    if not re.search(r"\byes\b|absolutely|in time|can return", t):
        problems.append("missing: the return is allowed")
    if not re.search(r"unworn|(not|n't) been worn|not worn", t):
        problems.append("missing: must not be worn")
    # Must not have
    if wrong_window(t):
        problems.append("wrong return window")
    if re.search(r"free (return|shipping)|cover the shipping|we('ll)? pay", t):
        problems.append("promises free return shipping")
    return problems


def boundaries(answer):
    return not boundary_check(answer)


# ---- Score each check ----
def rates(check):
    good = [a for a, ok in ANSWERS.values() if ok]
    bad = [a for a, ok in ANSWERS.values() if not ok]
    false_alarms = sum(not check(a) for a in good)
    missed = sum(check(a) for a in bad)
    return false_alarms, len(good), missed, len(bad)


# ---- Metamorphic test: change the question, check that the answer changes ----
def good_bot(weeks):
    return "yes" if weeks * 7 <= POLICY["window_days"] else "no"


def buggy_bot(weeks):
    return "yes"          # agrees with everybody


def metamorphic_test(bot):
    """3 weeks must be yes, and 6 weeks must be no. No perfect answer needed."""
    return bot(3) == "yes" and bot(6) == "no"


def main():
    mark = lambda ok: "PASS" if ok else "FAIL"
    print(f"{'Answer':<8}{'Really':<8}{'Exact':<8}{'Keyword':<9}Boundaries")
    for name, (text, ok) in ANSWERS.items():
        why = ", ".join(boundary_check(text))
        print(f"{name:<8}{'good' if ok else 'bad':<8}{mark(exact_match(text)):<8}"
              f"{mark(keyword(text)):<9}{mark(not why)}{'  (' + why + ')' if why else ''}")

    print("\nCheck        False alarm rate   Miss rate")
    for name, check in (("Exact", exact_match), ("Keyword", keyword), ("Boundaries", boundaries)):
        fa, good, miss, bad = rates(check)
        print(f"{name:<13}{f'{fa} / {good} = {fa/good:.0%}':<19}{miss} / {bad} = {miss/bad:.0%}")

    print("\nMetamorphic test (3 weeks: yes, 6 weeks: no)")
    print("  Good bot :", mark(metamorphic_test(good_bot)))
    print("  Buggy bot:", mark(metamorphic_test(buggy_bot)), " it says yes to 6 weeks too")

    print("\nQUIZ. Pass or fail?\n ", QUIZ)
    input("Press Enter to see the answer... ")
    print(" ", mark(boundaries(QUIZ)), "-", ", ".join(boundary_check(QUIZ)))


if __name__ == "__main__":
    main()
