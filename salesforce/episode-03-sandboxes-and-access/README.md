# Sandboxes, access and Login As

Files for Salesforce Testing with AI 3: **50 Test Leads in the Real Salesforce**

| File | Use it to |
|---|---|
| [sandbox-and-access-worksheet.xlsx](sandbox-and-access-worksheet.xlsx) | Work out if your test data fits in a sandbox, find the next refresh date, run five checks after a refresh, plan your test users and ask your admin for access. Includes a quiz. |
| [where-am-i.soql.txt](where-am-i.soql.txt) | Check whether you are in a sandbox, with one query |
| [stop-if-not-sandbox.apex](stop-if-not-sandbox.apex) | Stop a test data script if the org is not a sandbox |

**Space in KB** = number of records x KB per record (most records count as about 2 KB)

A free practice org is not a sandbox, so the query says false there and the script stops.

Never run test data scripts in production. Sandbox limits are from Salesforce Help, December 2026, so check yours in Setup, Storage Usage.

**Exercise:** pick one sandbox you use and fill in the first two sheets. Does your data fit, and can you refresh again before the release?

An independent resource, not affiliated with or endorsed by Salesforce.
