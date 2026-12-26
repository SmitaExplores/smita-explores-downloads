"""Where did "Thursday" come from?  Smita Explores, AI Concepts for Testers 1.

    python next_word.py                      watch one answer being written
    python next_word.py --runs 1000          ask 1,000 times and count the answers
    python next_word.py --learn messages.txt learn the scores from real sentences

Python 3.9 or newer, nothing to install. This is a toy: a real model reads
everything so far and scores many thousands of tokens. Here we look only at the
last word. The loop is the same: read, score, pick, add.
"""
import argparse
import random
import re
from collections import Counter, defaultdict

START = ["Your", "order", "will", "arrive"]
END = "<end>"

# Example numbers, made up for teaching. "arrive" and "on" match the video.
SCORES = {
    "arrive": {"on": 0.55, "in": 0.30, "by": 0.10, "soon": 0.05},
    "on": {"Thursday": 0.30, "Friday": 0.25, "Monday": 0.20,
           "Tuesday": 0.10, "Saturday": 0.10, "Wednesday": 0.05},
    "in": {"three": 0.60, "two": 0.40},
    "by": {"Friday": 0.50, "Monday": 0.50},
    "three": {"days": 1.0},
    "two": {"days": 1.0},
}


def learn(path):
    """Count which word follows which, then turn the counts into scores."""
    counts = defaultdict(Counter)
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            words = re.findall(r"[\w']+", line)
            for now, nxt in zip(words, words[1:] + [END]):
                counts[now][nxt] += 1
    return {w: {n: c / sum(nexts.values()) for n, c in nexts.items()}
            for w, nexts in counts.items()}


def write(scores, show=False):
    text = list(START)                                     # 1 READ everything so far
    while len(text) < 20:
        options = scores.get(text[-1])                     # 2 SCORE what could come next
        if not options:
            break
        pick = random.choices(list(options), list(options.values()))[0]    # 3 PICK one
        if show:
            print("\nREAD  ", " ".join(text))
            for word, p in sorted(options.items(), key=lambda x: -x[1]):
                print(f"SCORE  {word:<10}{p:>5.0%}  {'#' * round(p * 40)}{'  <- PICK' if word == pick else ''}")
        if pick == END:
            break
        text.append(pick)                                  # 4 ADD it, then go round again
    return " ".join(text)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--runs", type=int, default=1)
    p.add_argument("--learn", metavar="FILE")
    p.add_argument("--seed", type=int, help="use the same number to repeat a run exactly")
    a = p.parse_args()
    random.seed(a.seed)
    scores = learn(a.learn) if a.learn else SCORES

    if a.runs <= 1:
        print("\nANSWER ", write(scores, show=True) + ".")
        print("\nNobody looked up an order. Every number means likely. None of them means true.")
        return
    results = Counter(write(scores) for _ in range(a.runs))
    print(f"Same question, {a.runs} times: {len(results)} different answers\n")
    for text, n in results.most_common():
        print(f"{n:>6}  {n / a.runs:>6.1%}  {text}.")
    on, thu = scores.get("arrive", {}).get("on", 0), scores.get("on", {}).get("Thursday", 0)
    print(f'\nExpected for "on Thursday": {on:.0%} x {thu:.0%} = {on * thu:.1%}')


if __name__ == "__main__":
    main()
