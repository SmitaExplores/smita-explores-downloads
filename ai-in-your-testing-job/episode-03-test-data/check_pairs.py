"""Does every pair of values meet at least once?   Run it with: python check_pairs.py nine_rows.csv"""
import csv, sys
from itertools import combinations, product

name = sys.argv[1] if len(sys.argv) > 1 else "nine_rows.csv"
with open(name, encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
values = {c: sorted({r[c] for r in rows}) for c in rows[0]}      # a value that is missing from the file can't be found here

total, missing = 0, []
for a, b in combinations(values, 2):
    for x, y in product(values[a], values[b]):
        total += 1
        if not any(r[a] == x and r[b] == y for r in rows):
            missing.append(f"{x} + {y}")
everything = 1
for v in values.values():
    everything *= len(v)
print(f"All combinations: {everything}. Rows in this file: {len(rows)}.")
print(f"Pairs: {total}. Missing: {len(missing)}")
for m in missing:
    print(" -", m)
