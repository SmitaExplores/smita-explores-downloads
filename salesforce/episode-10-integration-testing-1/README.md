# Test an integration, part 1

Files for Salesforce Testing with AI 10: **1 Click, 2 Sofas: How to Test an API**

| File | Use it to |
|---|---|
| [integration-test-worksheet.xlsx](integration-test-worksheet.xlsx) | Work out how many records there should be, run six tests, compare fields, check the daily API limit, and see which day an order belongs to. Includes a quiz. |
| [web-orders.postman_collection.json](web-orders.postman_collection.json) | Import six sample requests into Postman: create, update, a wrong field, read back, and the daily limit |
| [setup-and-query.txt](setup-and-query.txt) | See what to create first, and copy a query that finds duplicate orders |

**Doubles** = records you have now - records there should be

Use the requests and the query in a sandbox or a free practice org, never in production. They have not been run in an org yet, so try them in a sandbox first. An access token is a key to your Salesforce: never share it, save it in these files or paste it into an AI tool.

**Exercise:** a website sends W-1, W-2, W-2, W-3, W-1, W-1. How many records should there be if every request says create, and how many with an external ID?

An independent resource, not affiliated with or endorsed by Salesforce.
