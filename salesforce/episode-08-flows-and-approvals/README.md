# Test flows and approvals

Files for Salesforce Testing with AI 8: **1 Deal Won, 4 Welcome Emails**

| File | Use it to |
|---|---|
| [flows-and-approvals-worksheet.xlsx](flows-and-approvals-worksheet.xlsx) | Count the emails one record should send, plan five tests for any flow, find the discounts to test at each approval limit, check your biggest record against the loop limit, and see which day a later step runs. Includes a quiz. |
| [flow-queries.txt](flow-queries.txt) | Copy three queries: which active flows run on save, which tasks your test created today, and who is holding up an approval |

**Emails expected** = number of saves that newly meet the conditions, if the flow runs only when a record is updated to meet them

If the flow runs every time, count every save where the conditions are met.

Run the queries as an admin, in a sandbox or a free practice org, and put your own record ID between the quotes. They have not been run in an org yet, so try them in a sandbox first. Never use real customer data.

**Exercise:** open the "1 Count the emails" sheet. A deal is won, saved again, reopened, then won again. How many emails does each setting send? Type Yes, Yes, No, Yes to check.

An independent resource, not affiliated with or endorsed by Salesforce.
