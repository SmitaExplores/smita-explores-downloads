# Validation rules, formulas and record types

Files for Salesforce Testing with AI 5: **The Rule That Never Said No**

| File | Use it to |
|---|---|
| [rules-and-formulas-worksheet.xlsx](rules-and-formulas-worksheet.xlsx) | Work out which records should save and which should be stopped, check a price formula, test each record type and go through five release checks. Includes a quiz. |
| [rule-and-query.txt](rule-and-query.txt) | Copy the validation rule (with the bug, and fixed), the formula field, the error message and the queries that count old records |

**Final price** = amount x (1 - discount)

In a validation rule, 20% is 0.20. In a query, the same 20% is 20. That difference is why the first rule never stops anything.

You need two custom fields on Opportunity: Discount (Percent) and Discount Reason (Text). Change the field names to match your org, and practise in a sandbox or a free practice org, never in production.

**Exercise:** change the limit to 15%. Which two discounts do you test first, and which of them should be stopped?

An independent resource, not affiliated with or endorsed by Salesforce.
