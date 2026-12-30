TRY IT ON THE PRACTICE PAGE (no Salesforce login needed)
1. Install Node.js. Put these files in a new folder, and open a terminal there.
2. npm init -y
3. npm install -D @playwright/test
4. npx playwright install chromium
5. npx playwright test
Five tests should pass. The practice page starts by itself.

BREAK IT ON PURPOSE
In practice-page.js, change "was created" to "was saved", and run it again. The first test must fail. Then change it back.

IN YOUR SANDBOX
These tests ran on the practice page. They have not been run in a real Salesforce org yet. Your page may have other labels or more required fields.
Use a sandbox and a test user, never production. Ask your admin how a script may log in there.
Save the login once:   npx playwright codegen YOUR-SANDBOX-ADDRESS --save-storage=state.json
state.json is like a key. Don't share it, and don't put it in your code repository.
In PowerShell:   $env:BASE_URL="YOUR-SANDBOX-ADDRESS"; $env:STATE="state.json"; npx playwright test new-lead
The test makes a real lead in the sandbox. Its name starts with Test-, so you can find and delete it.
