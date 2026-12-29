# Test a data migration, part 1

Files for Salesforce Testing with AI 12: **0 Errors, 1,200 Lost Links: Migration**

| File | Use it to |
|---|---|
| [migration-mapping-worksheet.xlsx](migration-mapping-worksheet.xlsx) | Check that every field has a home and every old value has a rule, plan the load order, count the lost links, and decide what to switch off during the load. Includes a quiz. |
| [1-accounts.csv](1-accounts.csv) | Load three made-up companies first |
| [2-contacts.csv](2-contacts.csv) | Load five made-up contacts next. One of them can't find its company |
| [load-and-count.txt](load-and-count.txt) | Follow the loading steps, and copy the queries that find contacts without a company |

**Links lost** = records without a parent after the load - records without a parent before it

Use the files in a sandbox or a free practice org, never in production. They have not been loaded or run in an org yet. Before you load, check that no flow sends emails to new contacts.

**Exercise:** before the move, 450 contacts had no company. After it, 1,130 have none. How many links were lost?

An independent resource, not affiliated with or endorsed by Salesforce.
