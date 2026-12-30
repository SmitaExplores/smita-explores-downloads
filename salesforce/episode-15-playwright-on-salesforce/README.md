# Test a Salesforce page with Playwright

Files for Salesforce Testing with AI 15: **Green Monday, Red Tuesday: Playwright**

| File | Use it to |
|---|---|
| [README.txt](README.txt) | Set everything up, run the tests on the practice page, and then try them in your sandbox |
| [new-lead.spec.js](new-lead.spec.js) | Test that a lead can be created, and that a lead without a company is stopped |
| [why-it-breaks.spec.js](why-it-breaks.spec.js) | See why ids and XPath break on pages like these (practice page only) |
| [practice-page.js](practice-page.js) | Run a small page that behaves like a Salesforce form, with no login needed |
| [playwright.config.js](playwright.config.js) | Run the tests on the practice page or in your sandbox |
| [screen-test-review-worksheet.xlsx](screen-test-review-worksheet.xlsx) | Review a screen test, work out what fixed waits cost, and decide what a red test means. Includes a quiz. |

**Minutes waiting in each run** = tests x waits in each test x seconds for each wait / 60

The tests pass on the practice page. They have not been run in a real Salesforce org yet, so your page may need other labels or more fields. Use a sandbox and a test user, never production. Never share your saved login file (state.json) or put it in a code repository.

**Exercise:** 60 tests have 4 fixed waits of 2 seconds. How long do they wait in one run?

An independent resource, not affiliated with or endorsed by Salesforce.
