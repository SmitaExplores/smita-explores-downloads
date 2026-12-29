# Test a data migration, part 2

Files for Salesforce Testing with AI 13: **Count Perfect, 171,000 Missing**

| File | Use it to |
|---|---|
| [migration-proof-worksheet.xlsx](migration-proof-worksheet.xlsx) | Compare counts and totals on both sides, work out how many records are wrong, plan the weekend and the last moment to go back, and decide go or no go. Includes a quiz. |
| [totals-queries.txt](totals-queries.txt) | Copy queries that count and total the orders for each year or month, and pick the biggest and oldest ten to check by hand |

**Records with the problem** = total difference / what one wrong record lost

A whole number means that you have probably found the whole bug.

Use the queries in a sandbox or a free practice org first. They have not been run in an org yet, and the object and field names are made up, so use your own.

**Exercise:** the count is the same, but the total is 45,000 too low. Each wrong order lost 90. How many orders are wrong?

An independent resource, not affiliated with or endorsed by Salesforce.
