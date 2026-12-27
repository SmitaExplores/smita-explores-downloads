"""Checks test data before you use it.   Run it with: python check_data.py ai_test_data.csv"""
import csv, sys
from datetime import date

name = sys.argv[1] if len(sys.argv) > 1 else "ai_test_data.csv"
with open(name, encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
problems, emails = [], [r["email"] for r in rows]

for email in sorted({e for e in emails if emails.count(e) > 1}):
    problems.append(f"{email} is used {emails.count(email)} times")
for r in rows:
    if not r["email"].endswith("@example.com"):
        problems.append(f"{r['test_id']}: {r['email']} may belong to a real person")
    items, sale, delivery, discount, total = (float(r[k]) for k in ("regular_items", "sale_items", "delivery", "discount", "total"))
    right = round(items + sale + delivery - discount, 2)
    if right != total:
        problems.append(f"{r['test_id']}: the total is {total:,.2f}, but it should be {right:,.2f}")
    try:
        date.fromisoformat(r["order_date"])
    except ValueError:
        problems.append(f"{r['test_id']}: {r['order_date']} is not a real date")
for limit in (999, 1000, 1001):                    # change these to your own limits
    if limit not in {float(r["regular_items"]) for r in rows}:
        problems.append(f"No row has regular items of {limit:,}")

print(f"{len(rows)} rows checked, {len(problems)} problems found")
for p in problems:
    print(" -", p)
