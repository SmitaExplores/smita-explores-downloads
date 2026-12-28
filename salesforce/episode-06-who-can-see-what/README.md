# Who can see what: objects, records and fields

Files for Salesforce Testing with AI 6: **Hidden on the Page, Visible in the Report**

| File | Use it to |
|---|---|
| [who-can-see-what-worksheet.xlsx](who-can-see-what-worksheet.xlsx) | Work out the expected access for each user before you test, check a confidential field in four places, and list the users who can see everything. Includes a quiz. |
| [access-queries.txt](access-queries.txt) | Copy two queries: can this user open this record, and who has View All Data or Modify All Data |

**Three questions, in this order:** object, record, field

Taking a field off the page doesn't lock it. Check the record page, a list view, a report and search, logged in as each test user.

Run the queries as an admin, in a sandbox or a free practice org, and put your own IDs between the quotes. Use test users and made-up records, never real customer data.

**Exercise:** in the first sheet, the default is Private and three of the five users can open the deal. Change the default to Public Read Only. How many can open it now, and who is still blocked?

An independent resource, not affiliated with or endorsed by Salesforce.
