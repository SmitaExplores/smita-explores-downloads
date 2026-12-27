"""Is this defect already in the list?   Run it with: python duplicate_check.py "your new title" """
import csv, sys

new = sys.argv[1] if len(sys.argv) > 1 else "SAVE10 discount is also taken from sale items"
words = lambda title: set(title.lower().split())
with open("old_defects.csv", encoding="utf-8-sig") as f:
    old = list(csv.DictReader(f))

def score(a, b):
    return len(words(a) & words(b)) / len(words(a) | words(b))

print("New:", new)
for d in sorted(old, key=lambda d: -score(new, d["title"])):
    s = score(new, d["title"])
    print(f"  {s:.2f}  {d['id']}  {d['title']}{'   <-- open this one and read it' if s >= 0.3 else ''}")
print("The score only compares words. Two titles can mean the same thing and still score low.")
