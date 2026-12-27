# Create test data that finds bugs

Files for AI in Your Testing Job 3: **Passed Monday, Failed Tuesday: Test Data**

| File | Use it to |
|---|---|
| [test data worksheet.xlsx](test%20data%20worksheet.xlsx) | Cut 36 combinations to 9 rows, and check AI's data. Includes a quiz. |
| [prompt - test data.txt](prompt%20-%20test%20data.txt) | Ask for test data without sharing real customers |
| [ai_test_data.csv](ai_test_data.csv) | Ten example rows from AI, mistakes included |
| [nine_rows.csv](nine_rows.csv) | Nine rows that cover every pair of values |
| [check_data.py](check_data.py) | Find problems in test data before you use it |
| [check_pairs.py](check_pairs.py) | Check that every pair of values meets at least once |

```
python check_data.py ai_test_data.csv
python check_pairs.py nine_rows.csv
```

Keep the files in one folder.

`check_data.py` is meant to find 5 problems in AI's ten rows.

**Exercise:** fix the ten rows until the script finds no problems.

The shop, customers and numbers are made up for teaching. Check your company's rules before you paste real work into an AI tool.
