"""A first sort of failed Playwright tests.   Run it with: python sort_failures.py results-run-1.json
To make your own file:  npx playwright test --reporter=json > results.json"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")          # so ₹ can be saved to a file

name = sys.argv[1] if len(sys.argv) > 1 else "results-run-1.json"
data = json.load(open(name, encoding="utf-8"))
groups = {}

def walk(suite):
    for spec in suite.get("specs", []):
        for t in spec["tests"]:
            if t["status"] == "expected":          # it passed
                groups.setdefault("passed", []).append((spec["title"], "")); continue
            errors = [e.get("message", "") for r in t["results"] for e in r.get("errors", [])]
            message = re.sub(r"\x1b\[[0-9;]*m", "", "\n".join(errors))
            if t["status"] == "flaky":      group = "timing"
            elif "Received" in message:     group = "check data, then shop"
            elif "waiting for" in message:  group = "script"       # keep this after "Received": those messages say "waiting for" too
            else:                           group = "look by hand"
            lines = [l.strip() for l in message.splitlines() if re.match(r"\s*(Expected|Received|- waiting for)", l)]
            groups.setdefault(group, []).append((spec["title"], " | ".join(dict.fromkeys(lines))[:150]))
    for s in suite.get("suites", []):
        walk(s)

walk(data)
for group in ("passed", "timing", "script", "check data, then shop", "look by hand"):
    found = groups.get(group, [])
    print(f"\n{group.upper()}: {len(found)}")
    if group != "passed":
        for title, why in found:
            print(f"  {title}\n      {why}")
