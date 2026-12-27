"""Which rules have no test?   Run it with: python coverage.py ai_test_cases.csv"""
import csv, sys
from collections import Counter

name = sys.argv[1] if len(sys.argv) > 1 else "ai_test_cases.csv"
with open(name, encoding="utf-8-sig") as f:
    tests = list(csv.DictReader(f))

rules = {f"R{n}" for n in range(1, 9)}            # change this to your own rules
covered = {test["rule"] for test in tests} & rules
count = Counter(test["rule"] for test in tests)

print(f"{len(tests)} tests")
for rule in sorted(rules):
    print(f"  {rule}: {count[rule]}{'   <-- no test' if not count[rule] else ''}")
print("Rules with no test:", ", ".join(sorted(rules - covered)) or "none")
print(f"Coverage: {len(covered)} of {len(rules)} rules = {len(covered) / len(rules):.1%}")
