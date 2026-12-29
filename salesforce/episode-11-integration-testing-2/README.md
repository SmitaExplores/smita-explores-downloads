# Test an integration, part 2

Files for Salesforce Testing with AI 11: **Down for a Weekend, 78 Orders Lost**

| File | Use it to |
|---|---|
| [connection-test-worksheet.xlsx](connection-test-worksheet.xlsx) | Find out which connection you probably have and what to test first, check that every row of a bulk job arrived, work out how many messages you could lose, and compare both systems day by day. Includes a quiz. |
| [count-both-sides.txt](count-both-sides.txt) | Copy a query that counts orders and adds up their total for each day, and see where to look in Setup |

**Messages you could lose** = (hours down - hours kept) x messages each hour

If the hours down are less than the hours kept, use 0. The listener still has to ask for what it missed.

Use the query in a sandbox or a free practice org first. It has not been run in an org yet, and the object and field names are made up, so use your own. Check how long Salesforce keeps each kind of message before you use the numbers.

**Exercise:** outbound messages are kept for 24 hours. The other system is down for 63 hours, and 2 messages come in each hour. How many could be lost?

An independent resource, not affiliated with or endorsed by Salesforce.
