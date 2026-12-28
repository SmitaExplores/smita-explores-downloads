# Practice org and test data

Files for Salesforce Testing with AI 4: **Your Test Data Is Too Perfect**

| File | Use it to |
|---|---|
| [20-test-leads.csv](20-test-leads.csv) | Practise an import: 20 made-up leads. 17 should load, and 3 should fail because a company or last name is missing. |
| [test-data-worksheet.xlsx](test-data-worksheet.xlsx) | Check your own file before you load it, plan five kinds of rows and keep a clean up log. Includes a quiz. |
| [count-and-clean-up.soql.txt](count-and-clean-up.soql.txt) | Count your test leads, and list them before you delete anything |
| [make-10-test-leads.apex](make-10-test-leads.apex) | Make 10 test leads. It stops if the org is not a sandbox or a Developer Edition org. |

**Should load** = all rows - rows with a missing required field

Every company name starts with the tag QA1 (or QA2 in the script), so you can find your test leads and remove only those. To count the script's leads, change QA1 to QA2 in the query.

Use these in a sandbox or a free practice org, never in production. Your org may have other required fields or duplicate rules, so your count can be different.

**Exercise:** add one row with the longest last name your org allows, and one that is a letter longer. Which one loads?

An independent resource, not affiliated with or endorsed by Salesforce.
