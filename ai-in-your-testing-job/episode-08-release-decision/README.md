# Test summary and release decision

Files for AI in Your Testing Job 8: **96% Passed. Would You Release It?**

| File | Use it to |
|---|---|
| [test summary worksheet.xlsx](test%20summary%20worksheet.xlsx) | Write a one-page summary, check your release rules, and work out who would notice. Includes a quiz. |
| [prompt - test summary.txt](prompt%20-%20test%20summary.txt) | Get a first draft with no claims you didn't test |
| [results-run-2.json](results-run-2.json) | Real results, run 2 |
| [results-run-3.json](results-run-3.json) | Real results, run 3 |
| [results-run-4.json](results-run-4.json) | Real results, run 4 |
| [summary.py](summary.py) | Take the numbers straight from a run |

```
python summary.py results-run-2.json
python summary.py results-run-3.json
python summary.py results-run-4.json
```

Keep the files in one folder.

**Pass rate** = tests passed ÷ tests run. For run 3, 23 ÷ 24 = 95.8%

**Exercise:** write three release rules for your own team that aren't a pass rate.

The shop, customers and numbers are made up for teaching. Check your company's rules before you paste real work into an AI tool.
