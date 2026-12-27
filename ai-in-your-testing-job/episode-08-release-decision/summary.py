"""The numbers for your test summary, straight from the run.   Run it with: python summary.py results-run-3.json"""
import json, sys

name = sys.argv[1] if len(sys.argv) > 1 else "results-run-3.json"
tests = json.load(open(name, encoding="utf-8"))
passed = [t for t in tests if t["status"] == "passed"]

print(f"Run: {len(tests)}   Passed: {len(passed)}   Not passed: {len(tests) - len(passed)}")
print(f"Pass rate: {len(passed) / len(tests):.1%}")
print("Failed:", ", ".join(f"{t['id']} {t['title']}" for t in tests if t not in passed) or "none")
