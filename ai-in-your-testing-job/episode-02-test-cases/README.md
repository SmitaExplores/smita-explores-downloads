# Turn requirements into test cases

Files for AI in Your Testing Job 2: **30 AI Test Cases Passed. 3 Rules Untested**

| File | Use it to |
|---|---|
| [test cases worksheet.xlsx](test%20cases%20worksheet.xlsx) | Work out coverage for each rule, and compare AI's 30 tests with the final 24. Includes a quiz. |
| [prompt - write test cases.txt](prompt%20-%20write%20test%20cases.txt) | Get test cases that each name a rule |
| [ai_test_cases.csv](ai_test_cases.csv) | The 30 example tests from AI, mistakes included |
| [final_test_cases.csv](final_test_cases.csv) | The 24 tests after the review |
| [coverage.py](coverage.py) | Find the rules with no test |

```
python coverage.py ai_test_cases.csv
python coverage.py final_test_cases.csv
```

Keep the files in one folder.

**Coverage** = rules with at least one test ÷ all rules. For AI's list, 5 ÷ 8 = 62.5%

**Exercise:** delete every R4 test from `final_test_cases.csv` and run the script again. What is the coverage now?

The shop, customers and numbers are made up for teaching. Check your company's rules before you paste real work into an AI tool.
