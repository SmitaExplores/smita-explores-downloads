# Objects, records and relationships

Files for Salesforce Testing with AI 2: **Delete One Customer, Lose 9 Records**

| File | Use it to |
|---|---|
| [delete-test-worksheet.xlsx](delete-test-worksheet.xlsx) | Work out what one delete should do, check a roll-up total, record what comes back after a restore, and read a record ID. Includes a quiz. |

**Expected left** = records before - records deleted

If any related record stops the delete, nothing is deleted.

Test deletes in a sandbox or practice org, never in production. Check each relationship's delete setting with your admin.

**Exercise:** pick one object in your org and fill in its related objects on the first sheet. Which ones would be left with an empty field?

An independent resource, not affiliated with or endorsed by Salesforce.
