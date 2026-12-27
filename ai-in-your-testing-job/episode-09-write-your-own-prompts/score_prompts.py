"""Which prompt is better?   Run it with: python score_prompts.py
Run each prompt five times. Each time, count how many of your rules have a test."""
RULES = 8                                          # change this to the number of your own rules
scores = {
    "Short prompt": [5, 4, 5, 6, 5],               # example scores: put your own here
    "Full prompt": [8, 7, 8, 8, 8],
}

for name, runs in scores.items():
    if not all(0 <= r <= RULES for r in runs):
        raise SystemExit(f"{name}: every score must be from 0 to {RULES}")
    covered, possible = sum(runs), len(runs) * RULES
    print(f"{name}: {covered} of {possible} = {covered / possible:.1%}   lowest run: {min(runs)} of {RULES}")
