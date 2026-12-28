# Test the security matrix

Files for Salesforce Testing with AI 7: **The Matrix Said No, Salesforce Said Yes**

| File | Use it to |
|---|---|
| [security-matrix-worksheet.xlsx](security-matrix-worksheet.xlsx) | Write your matrix, paste what Salesforce really gives, and see what matches, what is too much and what is too little. It also scores the risk, estimates the time and compares before and after a release. Includes a quiz. |
| [matrix-queries.txt](matrix-queries.txt) | Copy three queries: what can this user do with each object, who gave them delete on contacts, and who skips the sharing rules |

**Score** = how bad (1 to 3) x how likely (1 to 3)

Test by hand from a score of 6. You can change that number in the worksheet.

Run the queries as an admin, in a sandbox or a free practice org, and put your own user ID between the quotes. Use one test user for each user type, never real customer data.

**Exercise:** open the Compare sheet. One user has too much access and one has too little. Which users are they, for which objects, and which one would you fix first?

An independent resource, not affiliated with or endorsed by Salesforce.
