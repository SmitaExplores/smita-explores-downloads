# Run the tests and sort the failures

Files for AI in Your Testing Job 6: **7 Tests Didn't Pass. Only 3 Real Defects**

| File | Use it to |
|---|---|
| [failure log worksheet.xlsx](failure%20log%20worksheet.xlsx) | Record the cause of each failed test: shop, data, script or timing. Includes a quiz. |
| [prompt - sort the failures.txt](prompt%20-%20sort%20the%20failures.txt) | Make AI show its evidence for each cause |
| [results-run-1.json](results-run-1.json) | The real results of our first run |
| [sort_failures.py](sort_failures.py) | Sort failed Playwright tests into groups |

```
python sort_failures.py results-run-1.json
```

Keep the files in one folder.

**Pass rate** = tests passed ÷ tests run

To make this run yourself, use the [practice shop](../episode-05-test-case-to-script/practice-shop) from episode 5.

**Exercise:** sort the seven problems yourself before you run the script. Where do you disagree with it?

The shop, customers and numbers are made up for teaching. Check your company's rules before you paste real work into an AI tool.
