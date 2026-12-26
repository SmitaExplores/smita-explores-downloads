# The AI test oracle problem

Files for AI Testing video 2: **3 AI Answers, 1 Is Wrong. Can Your Test Catch It?**

| File | Use it to |
|---|---|
| [test-oracle-worksheet.xlsx](test-oracle-worksheet.xlsx) | Define a pass with your team, and calculate false alarm and miss rates. Includes a worked example and a quiz. |
| [oracle_checks.py](oracle_checks.py) | Compare exact match, keyword and boundary checks |

```
python oracle_checks.py
```

**The formulas**

- False alarm rate = good answers that failed ÷ all good answers
- Miss rate = bad answers that passed ÷ all bad answers

**Exercise:** add an answer of your own to `ANSWERS` that is wrong but still passes the boundary check. Then fix the check.
