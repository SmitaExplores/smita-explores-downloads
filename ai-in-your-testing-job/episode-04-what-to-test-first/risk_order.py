"""Which rules do we test first?   Run it with: python risk_order.py 12     (12 = how many tests you have time for)"""
import sys
from dataclasses import dataclass

@dataclass
class Rule:
    name: str
    harm: int
    chance: int
    tests: int
    @property
    def risk(self): return self.harm * self.chance

rules = [Rule("R1 10% off the items", 4, 5, 4), Rule("R2 minimum order", 3, 3, 4), Rule("R3 end date", 3, 3, 3), Rule("R4 basket changes", 4, 4, 2),
         Rule("R5 once per customer", 5, 3, 2), Rule("R6 one code per order", 4, 2, 2), Rule("R7 not on sale items", 3, 4, 2), Rule("R8 error message", 2, 2, 5)]   # example scores
places = int(sys.argv[1]) if len(sys.argv) > 1 else 12
all_risk, chosen = sum(r.risk for r in rules), []

rules.sort(key=lambda r: r.harm * r.chance, reverse=True)
for r in rules:
    if r.tests <= places:
        chosen.append(r); places -= r.tests

for r in rules:
    print(f"{'TEST' if r in chosen else 'skip':<5} {r.name:<24} risk {r.risk:>2}   tests {r.tests}")
done = sum(r.risk for r in chosen)
print(f"\nRisk covered: {done} of {all_risk} = {done / all_risk:.0%}. Places left: {places}")
